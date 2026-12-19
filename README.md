# Трекер спільних витрат (Shared Expense Tracker)

[![CI](https://github.com/nataliradcuk/engineering-culture-2026-kn42-radchuk/actions/workflows/ci.yml/badge.svg)](https://github.com/nataliradcuk/engineering-culture-2026-kn42-radchuk/actions/workflows/ci.yml)

## Призначення

Трекер спільних витрат — вебсервіс для обліку витрат під час подорожей, зустрічей та інших спільних заходів.
Він призначений для друзів, студентів та невеликих груп людей.
Сервіс реалізований на Python із використанням FastAPI та підтримує створення і перегляд записів, фільтрацію та сортування.
Дані зберігаються в оперативній пам'яті, а внутрішнє зведення доступне через захищений ендпойнт /summary.

## Вимоги

- Python 3.12 або новіший.
- Git 2.x.
- GNU Make 4.x.
- curl для перевірки API.
- Docker 24 або новіший для контейнерного запуску.

Альтернативно можна використовувати GitHub Codespaces.

## Запуск

На чистому локальному оточенні:

~~~bash
git clone https://github.com/nataliradcuk/engineering-culture-2026-kn42-radchuk.git
cd engineering-culture-2026-kn42-radchuk
sed 's/^APP_ENV=$/APP_ENV=local/' .env.example > .env
make run
~~~

Під час першого запуску автоматично створюється .venv та встановлюються залежності.

Якщо ви відкрили Codespace саме цього репозиторію, повторно клонувати його не потрібно. Почніть зі створення файлу .env за командою вище та виконайте make run.

У другому терміналі перевірте стан сервісу:

~~~bash
curl http://127.0.0.1:8000/health
~~~

Очікувана відповідь:

~~~json
{"status":"ok","version":"0.1.1"}
~~~

Документація API: http://127.0.0.1:8000/docs

Для зупинки локального сервісу натисніть Ctrl+C.

### Ендпойнти API

| Метод | Ендпойнт | Призначення |
| --- | --- | --- |
| GET | `/health` | Перевірка стану сервісу |
| GET | `/items` | Перегляд списку записів |
| POST | `/items` | Створення нового запису |
| GET | `/items/{item_id}` | Перегляд запису за ID |
| GET | `/summary` | Захищене внутрішнє зведення |

Приклад створення першого запису про витрату:

~~~bash
curl -i -X POST http://127.0.0.1:8000/items \
  -H "Content-Type: application/json" \
  -d '{"title":"Спільна вечеря","description":"Витрати на вечерю","status":"new"}'
~~~

Очікуваний HTTP-статус: `201 Created`.
Відповідь містить title, description, status, id та created_at.

Допустимі статуси: `new`, `in_progress`, `done`.

Фільтрація за статусом:

~~~bash
curl "http://127.0.0.1:8000/items?status=new"
~~~

Сортування від найновіших записів:

~~~bash
curl "http://127.0.0.1:8000/items?sort=-created_at"
~~~

Сортування від найстаріших записів:

~~~bash
curl "http://127.0.0.1:8000/items?sort=created_at"
~~~

### Запуск опублікованого релізу

~~~bash
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/nataliradcuk/engineering-culture-2026-kn42-radchuk:v0.1.1
~~~

Реліз v0.1.1 передує змінам безпеки ЛР7.
Для використання актуального коду застосовуйте локальний запуск з main.

## Конфігурація

Локальні налаштування можна зберігати у файлі .env.
Шаблон конфігурації знаходиться у .env.example.

| Змінна | Призначення | Типове значення |
| --- | --- | --- |
| APP_NAME | Назва сервісу | Starter Service |
| APP_ENV | Середовище виконання | Обов'язкова, без типового значення |
| APP_HOST | Адреса сервера | 127.0.0.1 |
| APP_PORT | Порт сервера | 8000 |
| APP_LOG_LEVEL | Рівень журналювання | info |
| APP_RELOAD | Автоматичний перезапуск | 0 |
| INTERNAL_API_KEY | Ключ доступу до /summary | Не заданий |

Для локальної роботи задайте APP_ENV=local.
Команда make run примусово встановлює APP_RELOAD=1.

Без INTERNAL_API_KEY сервіс запускається, але /summary повертає HTTP 401.
Ключі та інші конфіденційні значення не можна додавати до Git.

## Тести

~~~bash
make test
make lint
~~~

Очікуваний результат: 42 успішні тести та відсутність помилок Ruff.

Додаткові команди:

- make install — встановлення залежностей.
- make build — складання Docker-образу.
- make clean — очищення локального оточення та кешів.

## Документація

- [Документація репозиторію](docs/)
- [Сайт документації GitHub Pages](https://nataliradcuk.github.io/engineering-culture-2026-kn42-radchuk/)
- [Архітектурні рішення](docs/adr/)
- [Безпека](docs/security.md)
- [CI](docs/ci.md)
- [Процедура відкату](docs/rollback.md)
- [Правила розробки](CONTRIBUTING.md)

Зміни вносяться через окремі гілки та Pull Request.
У тестових даних не використовуються реальні персональні або фінансові відомості.
