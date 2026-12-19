"""HTTP-шар сервісу."""

import logging
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request

from app import __version__
from app.config import settings
from app.models import Item, ItemCreate, ItemStatus
from app.observability import get_metrics, log_event, record_request
from app.reports import router as reports_router
from app.storage import storage
from app.summary import router as summary_router

app = FastAPI(title=settings.app_name, version=__version__, lifespan=settings.lifespan)

log_event(
    "service.start",
    app_name=settings.app_name,
    environment=settings.app_env,
)
app.include_router(summary_router)
app.include_router(reports_router)


@app.middleware("http")
async def request_logging(request: Request, call_next):
    request_id = uuid4().hex
    request.state.request_id = request_id
    started = perf_counter()

    fields = {
        "request_id": request_id,
        "method": request.method,
        "path": request.url.path,
    }

    try:
        response = await call_next(request)
    except Exception as exc:
        record_request(500, (perf_counter() - started) * 1000)
        log_event(
            "request",
            logging.ERROR,
            **fields,
            status=500,
            duration_ms=round((perf_counter() - started) * 1000, 3),
            exception=type(exc).__name__,
        )
        raise

    status = response.status_code
    record_request(status, (perf_counter() - started) * 1000)
    level = logging.ERROR if status >= 500 else logging.WARNING if status >= 400 else logging.INFO

    log_event(
        "request",
        level,
        **fields,
        status=status,
        duration_ms=round((perf_counter() - started) * 1000, 3),
    )

    response.headers["X-Request-ID"] = request_id
    return response


@app.get("/health")
def health() -> dict[str, str]:
    """Проста перевірка живості."""
    return {"status": "ok", "version": __version__}


@app.get("/items", response_model=list[Item])
def list_items(
    status: ItemStatus | None = None,
    sort: str = "created_at",
) -> list[Item]:
    items = storage.list_all()

    if status is not None:
        items = [item for item in items if item.status == status]

    newest_first = sort.startswith("-")
    field = sort.lstrip("-")

    if field != "created_at":
        raise HTTPException(
            status_code=422,
            detail="Сортувати можна лише за created_at",
        )

    return sorted(
        items,
        key=lambda item: item.created_at,
        reverse=newest_first,
    )


@app.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate, request: Request) -> Item:
    item = storage.add(payload)
    log_event("item.created", item_id=item.id, request_id=request.state.request_id)
    return item


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    item = storage.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Запис не знайдено")
    return item


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    if not storage.delete(item_id):
        raise HTTPException(status_code=404, detail="Запис не знайдено")


@app.get("/metrics")
def metrics() -> dict:
    """Поточні метрики сервісу."""
    return get_metrics()
