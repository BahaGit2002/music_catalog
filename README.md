# Music Catalog API

Каталог исполнителей и их альбомов с песнями, построенный на Django Rest Framework.

## Описание

API предоставляет возможность управления каталогом музыки со следующей структурой:
- **Исполнитель** - название исполнителя
- **Альбом** - название, исполнитель, год выпуска
- **Песня** - название песни
- **Связь альбома с песнями** - порядковый номер песни в альбоме

Одна и та же песня может быть включена в несколько альбомов, но под разными порядковыми номерами.

## Технологии

- Django 5.2.5
- Django Rest Framework 3.16.1
- PostgreSQL
- Swagger/OpenAPI (drf-yasg)
- Docker & Docker Compose

## Структура API

### Основные эндпоинты:

- `GET /api/artists/` - список всех исполнителей
- `GET /api/artists/{id}/` - детальная информация об исполнителе
- `GET /api/artists/{id}/albums/` - альбомы исполнителя
- `GET /api/albums/` - список всех альбомов
- `GET /api/albums/{id}/` - детальная информация об альбоме
- `POST /api/albums/{id}/add_song/` - добавить песню в альбом
- `DELETE /api/albums/{id}/remove_song/` - удалить песню из альбома
- `GET /api/songs/` - список всех песен
- `GET /api/songs/{id}/` - детальная информация о песне
- `GET /api/songs/{id}/albums/` - альбомы, содержащие песню

### Swagger документация:
- `GET /swagger/` - интерактивная документация API
- `GET /redoc/` - альтернативная документация API

## Установка и запуск

### Способ 1: Docker Compose (рекомендуется)

#### Предварительные требования:
- Установленный Docker
- Установленный Docker Compose

#### Установка Docker (если не установлен):

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER
```

**macOS:**
```bash
# Установите Docker Desktop с официального сайта
# https://www.docker.com/products/docker-desktop
```

**Windows:**
```bash
# Установите Docker Desktop с официального сайта
# https://www.docker.com/products/docker-desktop
```

#### Запуск проекта:

1. Клонируйте репозиторий:
```bash
git clone https://github.com/BahaGit2002/music_catalog
cd music_catalog
```

2. Скопируйте файл с переменными окружения:
```bash
cp env.example .env
```

3. Запустите проект с помощью Docker Compose:
```bash
# Первый запуск (сборка образов)
docker-compose up --build

# Последующие запуски
docker-compose up

# Запуск в фоновом режиме
docker-compose up -d
```

4. Примените миграции (в новом терминале):
```bash
docker-compose exec web python manage.py migrate
```

5. Создайте суперпользователя (опционально):
```bash
docker-compose exec web python manage.py createsuperuser
```

6. Инициализируйте тестовые данные (опционально):
```bash
docker-compose exec web python init_data.py
```

7. Откройте браузер и перейдите по адресу:
   - API: http://localhost:8000/api/
   - Swagger: http://localhost:8000/swagger/
   - Admin: http://localhost:8000/admin/

#### Полезные команды Docker:

```bash
# Остановить контейнеры
docker-compose down

# Просмотр логов
docker-compose logs -f

# Перезапуск сервисов
docker-compose restart

# Удаление контейнеров и томов
docker-compose down -v

# Обновление зависимостей
docker-compose build --no-cache
```

### Способ 2: Локальная установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/BahaGit2002/music_catalog
cd music_catalog
```

2. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Настройте PostgreSQL:
   - Установите PostgreSQL
   - Создайте базу данных `music_catalog`
   - Создайте пользователя `postgres` с паролем `postgres`

5. Скопируйте файл с переменными окружения:
```bash
cp env.example .env
```

6. Примените миграции:
```bash
python3 manage.py migrate
```

7. Создайте суперпользователя (опционально):
```bash
python3 manage.py createsuperuser
```

9. Инициализируйте тестовые данные (опционально):
```bash
python3 init_data.py
```

10. Запустите сервер разработки:
```bash
python3 manage.py runserver
```

9. Откройте браузер и перейдите по адресу:
   - API: http://localhost:8000/api/
   - Swagger: http://localhost:8000/swagger/
   - Admin: http://localhost:8000/admin/

## Использование API

### Примеры запросов

#### Создание исполнителя:
```bash
curl -X POST http://localhost:8000/api/artists/ \
  -H "Content-Type: application/json" \
  -d '{"name": "The Beatles"}'
```

#### Создание альбома:
```bash
curl -X POST http://localhost:8000/api/albums/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Abbey Road", "artist": 1, "release_year": 1969}'
```

#### Создание песни:
```bash
curl -X POST http://localhost:8000/api/songs/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Come Together"}'
```

#### Добавление песни в альбом:
```bash
# Способ 1: Через специальный эндпоинт альбома
curl -X POST http://localhost:8000/api/albums/1/add_song/ \
  -H "Content-Type: application/json" \
  -d '{"song_id": 1, "track_number": 1}'

# Способ 2: Прямое создание связи альбом-песня
curl -X POST http://localhost:8000/api/album-songs/ \
  -H "Content-Type: application/json" \
  -d '{"album": 1, "song": 1, "track_number": 1}'
```

#### Удаление песни из альбома:
```bash
# Способ 1: Через специальный эндпоинт альбома
curl -X DELETE http://localhost:8000/api/albums/1/remove_song/ \
  -H "Content-Type: application/json" \
  -d '{"album_song_id": 1}'

# Способ 2: Прямое удаление связи
curl -X DELETE http://localhost:8000/api/album-songs/1/
```

#### Получение всех связей альбом-песня:
```bash
curl -X GET http://localhost:8000/api/album-songs/
```

## Структура проекта

```
music_catalog2/
├── catalog/                 # Основное приложение
│   ├── models.py           # Модели данных
│   ├── serializers.py      # Сериализаторы API
│   ├── views.py            # Представления API
│   ├── urls.py             # URL маршруты
│   ├── admin.py            # Админка Django
│   └── tests/              # Тесты
│       ├── test_models.py      # Тесты моделей
│       ├── test_serializers.py # Тесты сериализаторов
│       ├── test_views.py       # Тесты API views
│       ├── conftest.py         # Фикстуры pytest
│       └── __init__.py
├── music_catalog/          # Настройки проекта
│   ├── settings.py         # Настройки Django
│   ├── test_settings.py    # Настройки для тестов
│   └── urls.py             # Главные URL маршруты
├── requirements.txt        # Зависимости Python (для pip)
├── pyproject.toml          # Зависимости Poetry
├── docker-compose.yml      # Конфигурация Docker
├── Dockerfile             # Образ Docker
├── .env                   # Переменные окружения
├── init_data.py           # Скрипт инициализации данных
├── pytest.ini            # Конфигурация pytest
└── README.md              # Документация
```

## Переменные окружения

Создайте файл `.env` на основе `env.example`:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/music_catalog
ALLOWED_HOSTS=localhost,127.0.0.1
```

## Тестирование

Проект включает комплексную систему тестирования с использованием pytest.

### Запуск тестов

#### Базовые команды:

```bash
# Запуск всех тестов
pytest

# Запуск с подробным выводом
pytest -v

# Запуск с покрытием кода
pytest --cov=catalog --cov-report=html --cov-report=term-missing

# Запуск конкретного файла тестов
pytest catalog/tests/test_models.py
pytest catalog/tests/test_serializers.py
pytest catalog/tests/test_views.py

# Запуск конкретного теста
pytest catalog/tests/test_models.py::TestArtistModel::test_create_artist

# Запуск с фильтрацией по маркерам
pytest -m "not slow"
pytest -m "api"
pytest -m "unit"

# Быстрый запуск (без медленных тестов)
pytest -m "not slow" -q
```

### Структура тестов

- **`test_models.py`** - Тесты моделей Django (создание, валидация, связи)
- **`test_serializers.py`** - Тесты сериализаторов DRF (валидация, преобразование данных)
- **`test_views.py`** - Тесты API endpoints (CRUD операции, custom actions)
- **`conftest.py`** - Фикстуры pytest для переиспользования тестовых данных

### Покрытие тестами

Тесты покрывают:
- ✅ Создание, чтение, обновление, удаление всех моделей
- ✅ Валидация данных в сериализаторах
- ✅ Все API endpoints (GET, POST, PUT, DELETE)
- ✅ Custom actions (добавление/удаление песен из альбомов)
- ✅ Обработка ошибок и edge cases
- ✅ Интеграционные тесты полного рабочего процесса

### Фикстуры

В `conftest.py` определены фикстуры для переиспользования:
- `artist` - исполнитель
- `album` - альбом
- `song` - песня
- `album_song` - связь альбом-песня
- `sample_data` - полный набор тестовых данных

## Лицензия

BSD License
