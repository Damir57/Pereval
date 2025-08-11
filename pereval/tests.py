from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User, Coordinates, Level, Pereval, Image
from datetime import datetime
from django.utils import timezone


class PerevalAPITestCase(APITestCase):
    """Тесты для API перевалов"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        # Создаем тестового пользователя
        self.user = User.objects.create(
            email="test@example.com",
            name="Тест",
            second_name="Тестов",
            otc="Тестович",
            phone="87778887788"
        )
        
        # Создаем тестовые координаты
        self.coordinates = Coordinates.objects.create(
            latitude="11.1111",
            longitude="22.2222",
            height=3333
        )
        
        # Создаем тестовый уровень сложности
        self.level = Level.objects.create(
            winter="",
            summer="1A",
            autumn="",
            spring="2A"
        )
        
        # Создаем тестовый перевал
        self.pereval = Pereval.objects.create(
            beauty_title="пер.",
            title="Тестовый перевал",
            other_titles="тест",
            connect="0",
            add_time=timezone.now(),
            user=self.user,
            coordinates=self.coordinates,
            level=self.level
        )

    def test_create_pereval(self):
        """Тест создания нового перевала"""
        url = reverse('submit_data')
        data = {
            "beauty_title": "пер.",
            "title": "Новый перевал",
            "other_titles": "новый",
            "connect": "0",
            "add_time": "2023-10-30T15:13:14",
            "user": {
                "email": "new@example.com",
                "name": "Новый",
                "second_name": "Пользователь",
                "otc": "Тестович",
                "phone": "87778887789"
            },
            "coordinates": {
                "latitude": "12.1111",
                "longitude": "23.2222",
                "height": 4444
            },
            "level": {
                "winter": "",
                "summer": "2A",
                "autumn": "",
                "spring": "3A"
            },
            "images": [
                {
                    "data": "test_image1",
                    "title": "Основание"
                }
            ]
        }
        
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 201)
        self.assertEqual(response.data['message'], 'Success')
        self.assertIsNotNone(response.data['id'])

    def test_get_pereval(self):
        """Тест получения перевала по ID"""
        url = reverse('detail_pereval', kwargs={'pk': self.pereval.id})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Проверяем, что в ответе есть поле status со значением 200
        self.assertEqual(response.data.get('status'), 200)
        self.assertEqual(response.data['title'], 'Тестовый перевал')
        self.assertEqual(response.data['user']['email'], 'test@example.com')

    def test_get_pereval_not_found(self):
        """Тест получения несуществующего перевала"""
        url = reverse('detail_pereval', kwargs={'pk': 99999})
        response = self.client.get(url)
        
        # Django возвращает 404 для несуществующих записей
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_pereval(self):
        """Тест обновления перевала"""
        url = reverse('detail_pereval', kwargs={'pk': self.pereval.id})
        data = {
            "title": "Обновленный перевал",
            "coordinates": {
                "latitude": "13.1111",
                "longitude": "24.2222",
                "height": 5555
            }
        }
        
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 200)
        self.assertEqual(response.data['message'], 'Success')
        self.assertEqual(response.data['state'], 1)

    def test_update_pereval_wrong_status(self):
        """Тест обновления перевала с неподходящим статусом"""
        # Изменяем статус перевала
        self.pereval.status = 'accepted'
        self.pereval.save()
        
        url = reverse('detail_pereval', kwargs={'pk': self.pereval.id})
        data = {"title": "Обновленный перевал"}
        
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['status'], 400)
        self.assertEqual(response.data['message'], "Status is not 'new'")
        self.assertEqual(response.data['state'], 0)

    def test_get_perevals_by_email(self):
        """Тест получения перевалов по email пользователя"""
        url = reverse('submit_data') + '?user_email=test@example.com'
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 200)
        self.assertEqual(response.data['message'], 'Success')
        self.assertEqual(len(response.data['data']), 1)
        self.assertEqual(response.data['data'][0]['title'], 'Тестовый перевал')

    def test_get_perevals_by_email_not_found(self):
        """Тест получения перевалов несуществующего пользователя"""
        url = reverse('submit_data') + '?user_email=nonexistent@example.com'
        response = self.client.get(url)
        
        # Django возвращает 404 для несуществующих пользователей
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_perevals_without_email(self):
        """Тест получения перевалов без указания email"""
        url = reverse('submit_data')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['status'], 400)
        self.assertEqual(response.data['message'], 'Email parameter is required')


class UserModelTestCase(TestCase):
    """Тесты для модели User"""
    
    def test_user_creation(self):
        """Тест создания пользователя"""
        user = User.objects.create(
            email="test@example.com",
            name="Тест",
            second_name="Тестов",
            otc="Тестович",
            phone="87778887788"
        )
        
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.name, "Тест")
        self.assertEqual(str(user), "Тестов Тест Тестович")

    def test_user_unique_email(self):
        """Тест уникальности email"""
        User.objects.create(
            email="test@example.com",
            name="Тест",
            second_name="Тестов",
            otc="Тестович",
            phone="87778887788"
        )
        
        with self.assertRaises(Exception):
            User.objects.create(
                email="test@example.com",
                name="Другой",
                second_name="Пользователь",
                otc="Тестович",
                phone="87778887789"
            )


class PerevalModelTestCase(TestCase):
    """Тесты для модели Pereval"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        self.user = User.objects.create(
            email="test@example.com",
            name="Тест",
            second_name="Тестов",
            otc="Тестович",
            phone="87778887788"
        )
        
        self.coordinates = Coordinates.objects.create(
            latitude="11.1111",
            longitude="22.2222",
            height=3333
        )
        
        self.level = Level.objects.create(
            winter="",
            summer="1A",
            autumn="",
            spring="2A"
        )

    def test_pereval_creation(self):
        """Тест создания перевала"""
        pereval = Pereval.objects.create(
            beauty_title="пер.",
            title="Тестовый перевал",
            other_titles="тест",
            connect="0",
            add_time=timezone.now(),
            user=self.user,
            coordinates=self.coordinates,
            level=self.level
        )
        
        self.assertEqual(pereval.title, "Тестовый перевал")
        self.assertEqual(pereval.status, "new")
        self.assertEqual(pereval.user, self.user)
        self.assertEqual(str(pereval), "Тестовый перевал - Тест (new)")

    def test_pereval_status_choices(self):
        """Тест выбора статуса перевала"""
        pereval = Pereval.objects.create(
            beauty_title="пер.",
            title="Тестовый перевал",
            other_titles="тест",
            connect="0",
            add_time=timezone.now(),
            user=self.user,
            coordinates=self.coordinates,
            level=self.level,
            status="accepted"
        )
        
        self.assertEqual(pereval.status, "accepted")
        self.assertIn(pereval.status, [choice[0] for choice in Pereval.STATUS_CHOICES])
