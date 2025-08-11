# PerevalAPI

API для работы с данными о перевалах. Проект позволяет создавать, обновлять и получать информацию о перевалах.

## Что умеет проект

- Создавать новые записи о перевалах
- Получать информацию о перевалах по ID
- Получать список перевалов по email пользователя
- Обновлять информацию о перевалах (только для записей со статусом 'new')
- Работать с SQLite и PostgreSQL
- Запускать тесты

## Как установить и настроить

### 1. Скачать проект

```bash
git clone https://github.com/Damir57/Pereval
```

### 2. Установить библиотеки

```bash
pip install -r requirements.txt
```

### 3. Настройка базы данных

Проект может работать с двумя базами данных:

**SQLite (простая, по умолчанию, удобна для быстрой проверки)**
Если ничего не настраивать, проект сам использует SQLite.

**PostgreSQL (сложная, но лучше)**
Если хотите использовать PostgreSQL, нужно установить переменные окружения:

*Windows (PowerShell):*
```powershell
$env:FSTR_DB_HOST="localhost"
$env:FSTR_DB_PORT="5432"
$env:FSTR_DB_LOGIN="postgres"
$env:FSTR_DB_PASS="your_password_here"
$env:FSTR_DB_NAME="pereval_db"
```

*Windows (Command Prompt):*
```cmd
set FSTR_DB_HOST=localhost
set FSTR_DB_PORT=5432
set FSTR_DB_LOGIN=postgres
set FSTR_DB_PASS=your_password_here
set FSTR_DB_NAME=pereval_db
```

*Linux/macOS:*
```bash
export FSTR_DB_HOST=localhost
export FSTR_DB_PORT=5432
export FSTR_DB_LOGIN=postgres
export FSTR_DB_PASS=your_password_here
export FSTR_DB_NAME=pereval_db
```

*Файл .env (для разработки):*
Создайте файл `.env` в корневой директории проекта или используйте `env_example.txt` как шаблон:
```
# Настройки базы данных PostgreSQL
FSTR_DB_HOST=localhost
FSTR_DB_PORT=5432
FSTR_DB_LOGIN=postgres
FSTR_DB_PASS=your_password_here
FSTR_DB_NAME=pereval_db

# Настройки Django
DEBUG=True
SECRET_KEY=your-secret-key-here

# Настройки безопасности
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 4. Создать базу данных

```bash
python manage.py migrate
```

### 5. Создать админа (не обязательно)

```bash
python manage.py createsuperuser
```

### 6. Запустить сервер

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://127.0.0.1:8000/

## API - что умеет

### POST /submitData/
Создать новую запись о перевале

### GET /submitData/{id}/
Получить информацию о перевале по ID

### PATCH /submitData/{id}/
Обновить информацию о перевале (только для записей со статусом 'new')

### GET /submitData/?user_email=email
Получить список перевалов по email пользователя

## Как тестировать

### Запустить все тесты:
```bash
python manage.py test
```

### Тестировать API:
```bash
python test_api.py
```

### Проверить данные в базе:
```bash
python check_data.py
```

## Модели данных (таблицы в базе)

### User (Пользователь)
- `email` - Email (уникальный)
- `name` - Имя
- `second_name` - Фамилия
- `otc` - Отчество
- `phone` - Телефон (с проверкой формата)

### Coordinates (Координаты)
- `latitude` - Широта (число с запятой)
- `longitude` - Долгота (число с запятой)
- `height` - Высота (целое число)

### Level (Уровень сложности)
- `winter` - Зима (1A-6B)
- `summer` - Лето (1A-6B)
- `autumn` - Осень (1A-6B)
- `spring` - Весна (1A-6B)

### Image (Изображение)
- `title` - Название
- `data` - Данные изображения (base64)
- `pass_obj` - Связь с перевалом

### Pereval (Перевал)
- `beauty_title` - Основное название
- `title` - Название
- `other_titles` - Другие названия
- `connect` - Соединение
- `add_time` - Время добавления
- `user` - Связь с пользователем
- `coordinates` - Связь с координатами
- `level` - Связь с уровнем сложности
- `status` - Статус (new/pending/accepted/rejected)
- `created` - Дата создания

## Статусы перевалов

- `new` - Новая заявка (можно редактировать)
- `pending` - На рассмотрении
- `accepted` - Заявка принята
- `rejected` - Заявка отклонена

## Уровни сложности

- `1A`, `1B` - Начальный уровень
- `2A`, `2B` - Средний уровень
- `3A`, `3B` - Продвинутый уровень
- `4A`, `4B` - Экспертный уровень
- `5A`, `5B` - Мастерский уровень
- `6A`, `6B` - Высший уровень

## Что я использовал

- Django 4.2.7 - основной фреймворк
- Django REST Framework 3.14.0 - для API
- psycopg2-binary 2.9.9 - для работы с PostgreSQL
- Pillow 10.1.0 - для работы с изображениями
- python-decouple 3.8 - для переменных окружения
- django-cors-headers 4.3.1 - для CORS
- requests 2.31.0 - для тестирования
