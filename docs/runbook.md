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
