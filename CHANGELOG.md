## Что поменял

- Разделил код по слоям:
  - `api` — роуты
  - `services` — бизнес-логика
  - `repositories` — работа с БД
  - `db` — подключение SQLAlchemy
  - `core` — настройки
  - `tasks` — Celery задачи

- Вынес роуты из `app.py` в:
  - `src/api/routes/files.py`
  - `src/api/routes/alerts.py`

- `app.py` теперь только собирает приложение:
  - CORS
  - подключение роутов

- Разбил старый `service.py`:
  - `FileService` (файлы)
  - `AlertService` (алерты)
  - `FileRepository` / `AlertRepository` (запросы к БД)

- Вынес конфиг в `src/core/settings.py`:
  - `DB_URL`
  - `REDIS_URL`
  - `STORAGE_DIR`

- Сделал единый модуль сессий БД: `src/db/session.py`