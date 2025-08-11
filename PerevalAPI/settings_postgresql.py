"""
Настройки Django для PostgreSQL
Используйте этот файл для продакшена
"""

import os
from .settings import *

# Получаем параметры базы данных из переменных окружения
FSTR_DB_HOST = os.getenv('FSTR_DB_HOST', 'localhost')
FSTR_DB_PORT = os.getenv('FSTR_DB_PORT', '5432')
FSTR_DB_LOGIN = os.getenv('FSTR_DB_LOGIN', 'postgres')
FSTR_DB_PASS = os.getenv('FSTR_DB_PASS', 'postgres')
FSTR_DB_NAME = os.getenv('FSTR_DB_NAME', 'pereval_db')

# Настройки базы данных PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': FSTR_DB_NAME,
        'USER': FSTR_DB_LOGIN,
        'PASSWORD': FSTR_DB_PASS,
        'HOST': FSTR_DB_HOST,
        'PORT': FSTR_DB_PORT,
    }
}

# Настройки безопасности для продакшена
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']

# Настройки статических файлов
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Настройки безопасности
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Настройки CORS для продакшена
CORS_ALLOWED_ORIGINS = [
    "https://your-domain.com",
    "https://www.your-domain.com",
]

# Отключаем CORS для всех доменов в продакшене
CORS_ALLOW_ALL_ORIGINS = False 