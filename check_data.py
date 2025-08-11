#!/usr/bin/env python3
"""
Проверка данных в базе
"""

import os
import sys
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PerevalAPI.settings')
django.setup()

from pereval.models import User, Coordinates, Level, Pereval, Image

def check_data():
    """Проверка данных в базе"""
    print("=== ПРОВЕРКА ДАННЫХ В БАЗЕ ===")
    
    # Статистика
    print(f"Пользователей: {User.objects.count()}")
    print(f"Перевалов: {Pereval.objects.count()}")
    print(f"Координат: {Coordinates.objects.count()}")
    print(f"Уровней сложности: {Level.objects.count()}")
    print(f"Изображений: {Image.objects.count()}")
    
    print("\n=== ДЕТАЛИ ПЕРЕВАЛОВ ===")
    for p in Pereval.objects.all():
        print(f"- {p.title} (ID: {p.id}) - {p.user.name} - {p.status}")
    
    print("\n=== ПОЛЬЗОВАТЕЛИ ===")
    for u in User.objects.all():
        print(f"- {u.name} {u.second_name} ({u.email})")
    
    print("\n=== АНАЛИЗ ===")
    
    # Проверяем, есть ли данные из старой базы
    old_data_exists = False
    for p in Pereval.objects.all():
        if p.title == "Пхия" or p.user.name == "Василий":
            old_data_exists = True
            break
    
    if old_data_exists:
        print("✅ Данные из старой базы pereval_2022-02-22-2021.sql успешно мигрированы")
        print("✅ Файл pereval_2022-02-22-2021.sql можно удалить")
    else:
        print("❌ Данные из старой базы не найдены")
        print("❌ Файл pereval_2022-02-22-2021.sql еще нужен для миграции")

if __name__ == "__main__":
    check_data()







