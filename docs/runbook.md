# Runbook

## Як запустити

```bash
APP_ENV=local make run
```

Очікуваний результат: Application startup complete.

## Як перевірити, що сервіс живий

В окремому терміналі:

```bash
curl -f http://127.0.0.1:8000/health
```

Очікуваний результат:

```json
{"status":"ok","version":"0.1.0"}
```

Перевірка списку записів:

```bash
curl -f http://127.0.0.1:8000/items
```

Для порожнього сховища очікується [].

## Де логи

Локальні логи:

```bash
APP_ENV=local make run 2>&1 | tee /tmp/service.log
```

Перегляд логів в окремому терміналі:

```bash
tail -n 50 /tmp/service.log
```

Для Docker:

```bash
docker ps
docker logs --tail 100 release-fixed
```

## Як відкотити реліз

Зупинити поточний контейнер:

```bash
docker stop release-fixed
```

Подальші команди та перевірка відновлення:
[Процедура відкату](rollback.md).

## Інцидент: GET /items повертає HTTP 500

### Виявлення

- Перевірити /metrics та errors_total.
- Знайти HTTP 500 у файлі incident.log.
- Перевірити traceback та ZeroDivisionError.
- Зафіксувати час, request_id і кількість помилок.

Команди діагностики:

```bash
curl -s http://127.0.0.1:8000/metrics
grep '"status": 500' incident.log
grep 'ZeroDivisionError' incident.log
```

### Відновлення

1. Зберегти логи інциденту.
2. Визначити проблемний коміт.
3. Створити revert через pull request.
4. Дочекатися CI та злити PR.
5. Оновити локальний main.
6. Зупинити старий процес сервера.
7. Запустити відновлену версію.
8. Перевірити обнулення метрик.

Команди перевірки:

```bash
python tools/healthcheck.py http://127.0.0.1:8000
python tools/load.py --seconds 120
```

Критерії відновлення:

- Healthcheck повертає код 0.
- HTTP 500 відсутні.
- Доступність не нижче 99.9%.
- Не менше 95% запитів виконуються за 100 мс.
- Сервіс стабільний після 90 секунд.

Зафіксувати час відновлення та оформити постмортем.

[Postmortem інциденту](postmortems/2026-12-19-archive-incident.md).
