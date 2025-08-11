from django.urls import path
from .views import PerevalCreateView, PerevalDetailView

urlpatterns = [
    # POST /submitData/ - Создание новой записи
    # GET /submitData/?user_email=email - Получение записей по email пользователя
    path('submitData/', PerevalCreateView.as_view(), name='submit_data'),
    
    # GET /submitData/{id}/ - Получение записи по ID
    # PATCH /submitData/{id}/ - Обновление записи
    path('submitData/<int:pk>/', PerevalDetailView.as_view(), name='detail_pereval'),
] 