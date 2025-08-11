#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path


def load_env_variables():
    """Загружает переменные окружения из файла .env если он существует"""
    env_file = Path(__file__).parent / '.env'
    
    if env_file.exists():
        try:
            with open(env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
        except UnicodeDecodeError:
            # Попробуем другие кодировки
            try:
                with open(env_file, 'r', encoding='cp1251') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#') and '=' in line:
                            key, value = line.split('=', 1)
                            os.environ[key.strip()] = value.strip()
            except UnicodeDecodeError:
                # Если не удается прочитать файл, просто пропускаем его
                pass


def main():
    """Run administrative tasks."""
    # Загружаем переменные окружения перед установкой настроек Django
    load_env_variables()
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PerevalAPI.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
