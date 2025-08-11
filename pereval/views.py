from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.http import Http404
from django.db import transaction
from .models import Pereval, User, Image
from .serializers import (
    PerevalSerializer, 
    PerevalDetailSerializer, 
    PerevalUpdateSerializer
)


class PerevalCreateView(APIView):
    """Представление для создания новой записи о перевале и получения списка по email"""
    
    def post(self, request):
        """POST /submitData/ - Создание новой записи о перевале"""
        try:
            with transaction.atomic():
                serializer = PerevalSerializer(data=request.data)
                if serializer.is_valid():
                    pereval = serializer.save()
                    
                    # Обрабатываем изображения, если они есть
                    images_data = request.data.get('images', [])
                    for image_data in images_data:
                        Image.objects.create(
                            title=image_data.get('title', ''),
                            data=image_data.get('data', ''),
                            pass_obj=pereval
                        )
                    
                    return Response({
                        'status': 201,
                        'message': 'Success',
                        'id': pereval.id
                    }, status=status.HTTP_201_CREATED)
                else:
                    return Response({
                        'status': 400,
                        'message': 'Validation error: ' + str(serializer.errors),
                        'id': None
                    }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'status': 500,
                'message': f'Ошибка при создании записи: {str(e)}',
                'id': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def get(self, request):
        """GET /submitData/?user_email=email - Получение записей по email пользователя"""
        user_email = request.query_params.get('user_email')
        if user_email:
            try:
                user = get_object_or_404(User, email=user_email)
                perevals = Pereval.objects.filter(user=user)
                serializer = PerevalDetailSerializer(perevals, many=True)
                return Response({
                    'status': 200,
                    'message': 'Success',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            except Http404:
                return Response({
                    'status': 404,
                    'message': 'User not found',
                    'data': []
                }, status=status.HTTP_404_NOT_FOUND)
        else:
            return Response({
                'status': 400,
                'message': 'Email parameter is required',
                'data': []
            }, status=status.HTTP_400_BAD_REQUEST)


class PerevalDetailView(APIView):
    """Представление для получения и обновления записи о перевале"""
    
    def get(self, request, pk):
        """GET /submitData/{id}/ - Получение записи по ID"""
        try:
            pereval = get_object_or_404(Pereval, pk=pk)
            serializer = PerevalDetailSerializer(pereval)
            response_data = {
                'status': 200,
                'message': 'Success',
                'id': pereval.id,
            }
            response_data.update(serializer.data)
            return Response(response_data, status=status.HTTP_200_OK)
        except Http404:
            return Response({
                'status': 404,
                'message': 'Such a record does not exist',
                'id': None
            }, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        """PATCH /submitData/{id}/ - Обновление записи"""
        try:
            pereval = get_object_or_404(Pereval, pk=pk)
            
            # Проверяем статус записи
            if pereval.status != 'new':
                return Response({
                    'status': 400,
                    'message': "Status is not 'new'",
                    'state': 0
                }, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                serializer = PerevalUpdateSerializer(pereval, data=request.data, partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response({
                        'status': 200,
                        'message': 'Success',
                        'state': 1
                    }, status=status.HTTP_200_OK)
                else:
                    return Response({
                        'status': 400,
                        'message': 'Validation error: ' + str(serializer.errors),
                        'state': 0
                    }, status=status.HTTP_400_BAD_REQUEST)
        except Http404:
            return Response({
                'status': 404,
                'message': 'Such a record does not exist',
                'state': 0
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'status': 500,
                'message': f'Ошибка при обновлении записи: {str(e)}',
                'state': 0
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)






