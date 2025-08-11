#!/usr/bin/env python3
"""
Скрипт для тестирования API перевалов
"""

import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_create_pereval():
    """Тест создания перевала"""
    url = f"{BASE_URL}/submitData/"
    
    data = {
        "beauty_title": "пер.",
        "title": "Тестовый перевал",
        "other_titles": "тест",
        "connect": "0",
        "add_time": "2025-08-01T15:13:14",
        "user": {
            "email": f"test{int(time.time())}@example.com",
            "name": "Имя",
            "second_name": "Фамилия",
            "otc": "Отчество",
            "phone": "82223334455"
        },
        "coordinates": {
            "latitude": 11.1111,
            "longitude": 22.2222,
            "height": 3333
        },
        "level": {
            "winter": "",
            "summer": "1A",
            "autumn": "",
            "spring": "2A"
        },
        "images": [
            {
                "data": "test_image1",
                "title": "Основание"
            }
        ]
    }
    
    print("Тестирование создания перевала...")
    print(f"URL: {url}")
    print(f"Данные: {json.dumps(data, indent=2, ensure_ascii=False)}")
    
    try:
        response = requests.post(url, json=data)
        print(f"Статус код: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 201:
            pereval_id = response.json().get('id')
            print(f"Создан перевал с ID: {pereval_id}")
            return pereval_id
        else:
            print("Ошибка при создании перевала")
            return None
            
    except Exception as e:
        print(f"Ошибка: {e}")
        return None

def test_get_pereval(pereval_id):
    """Тест получения перевала"""
    if not pereval_id:
        print("ID перевала не указан")
        return
    
    url = f"{BASE_URL}/submitData/{pereval_id}/"
    
    print(f"\nТестирование получения перевала...")
    print(f"URL: {url}")
    
    try:
        response = requests.get(url)
        print(f"Статус код: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
    except Exception as e:
        print(f"Ошибка: {e}")

def test_get_perevals_by_email():
    """Тест получения перевалов по email"""
    url = f"{BASE_URL}/submitData/?user_email=test@example.com"
    
    print(f"\nТестирование получения перевалов по email...")
    print(f"URL: {url}")
    
    try:
        response = requests.get(url)
        print(f"Статус код: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
    except Exception as e:
        print(f"Ошибка: {e}")

def test_update_pereval(pereval_id):
    """Тест обновления перевала"""
    if not pereval_id:
        print("ID перевала не указан")
        return
    
    url = f"{BASE_URL}/submitData/{pereval_id}/"
    
    data = {
        "title": "Обновленный перевал",
        "coordinates": {
            "latitude": 12.1111,
            "longitude": 23.2222,
            "height": 4444
        }
    }
    
    print(f"\nТестирование обновления перевала...")
    print(f"URL: {url}")
    print(f"Данные: {json.dumps(data, indent=2, ensure_ascii=False)}")
    
    try:
        response = requests.patch(url, json=data)
        print(f"Статус код: {response.status_code}")
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    print("=== Тестирование API перевалов ===\n")
    
    # Тест создания перевала
    pereval_id = test_create_pereval()
    
    # Тест получения перевала
    test_get_pereval(pereval_id)
    
    # Тест получения перевалов по email
    test_get_perevals_by_email()
    
    # Тест обновления перевала
    test_update_pereval(pereval_id)
    
    print("\n=== Тестирование завершено ===") 