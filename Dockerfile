FROM python:3.12-slim

WORKDIR /app

# Конфігурація через змінні середовища
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# Встановлення залежностей окремим шаром
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Створення непривілейованого користувача
RUN groupadd --system appuser \
    && useradd --system --gid appuser appuser

COPY --chown=appuser:appuser src/ ./src/

USER appuser

# Запуск сервісу з конфігурацією середовища
EXPOSE 8000

CMD ["python", "-m", "app"]
