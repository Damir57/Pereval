from rest_framework import serializers
from .models import User, Coordinates, Level, Image, Pereval


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для модели User"""
    class Meta:
        model = User
        fields = ['email', 'name', 'second_name', 'otc', 'phone']


class CoordinatesSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Coordinates"""
    class Meta:
        model = Coordinates
        fields = ['latitude', 'longitude', 'height']


class LevelSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Level"""
    class Meta:
        model = Level
        fields = ['winter', 'summer', 'autumn', 'spring']


class ImageSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Image"""
    class Meta:
        model = Image
        fields = ['data', 'title']


class PerevalSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Pereval"""
    user = UserSerializer()
    coordinates = CoordinatesSerializer()
    level = LevelSerializer()
    images = ImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Pereval
        fields = [
            'id', 'beauty_title', 'title', 'other_titles', 'connect', 
            'add_time', 'user', 'coordinates', 'level', 'images', 
            'status', 'created'
        ]
        read_only_fields = ['id', 'status', 'created']

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        coordinates_data = validated_data.pop('coordinates')
        level_data = validated_data.pop('level')
        
        # Создаем или получаем пользователя
        user, created = User.objects.get_or_create(
            email=user_data['email'],
            defaults=user_data
        )
        
        # Создаем координаты
        coordinates = Coordinates.objects.create(**coordinates_data)
        
        # Создаем уровень сложности
        level = Level.objects.create(**level_data)
        
        # Создаем перевал
        pereval = Pereval.objects.create(
            user=user,
            coordinates=coordinates,
            level=level,
            **validated_data
        )
        
        return pereval

    def update(self, instance, validated_data):
        # Проверяем, что статус позволяет редактирование
        if instance.status != 'new':
            raise serializers.ValidationError(
                "Редактирование возможно только для записей со статусом 'new'"
            )
        
        # Обновляем связанные объекты
        if 'coordinates' in validated_data:
            coordinates_data = validated_data.pop('coordinates')
            for attr, value in coordinates_data.items():
                setattr(instance.coordinates, attr, value)
            instance.coordinates.save()
        
        if 'level' in validated_data:
            level_data = validated_data.pop('level')
            for attr, value in level_data.items():
                setattr(instance.level, attr, value)
            instance.level.save()
        
        # Обновляем основные поля перевала
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        return instance


class PerevalDetailSerializer(PerevalSerializer):
    """Сериализатор для детального представления перевала"""
    user = UserSerializer(read_only=True)
    coordinates = CoordinatesSerializer(read_only=True)
    level = LevelSerializer(read_only=True)
    images = ImageSerializer(many=True, read_only=True)
    
    class Meta(PerevalSerializer.Meta):
        fields = [
            'id', 'beauty_title', 'title', 'other_titles', 'connect', 
            'add_time', 'user', 'coordinates', 'level', 'images', 
            'created'
        ]
        read_only_fields = ['id', 'created', 'user', 'coordinates', 'level', 'images']


class PerevalUpdateSerializer(serializers.ModelSerializer):
    """Сериализатор для обновления перевала"""
    coordinates = CoordinatesSerializer()
    level = LevelSerializer()
    
    class Meta:
        model = Pereval
        fields = [
            'beauty_title', 'title', 'other_titles', 'connect', 
            'add_time', 'coordinates', 'level'
        ]
    
    def update(self, instance, validated_data):
        # Проверяем, что статус позволяет редактирование
        if instance.status != 'new':
            raise serializers.ValidationError(
                "Редактирование возможно только для записей со статусом 'new'"
            )
        
        # Обновляем связанные объекты
        if 'coordinates' in validated_data:
            coordinates_data = validated_data.pop('coordinates')
            for attr, value in coordinates_data.items():
                setattr(instance.coordinates, attr, value)
            instance.coordinates.save()
        
        if 'level' in validated_data:
            level_data = validated_data.pop('level')
            for attr, value in level_data.items():
                setattr(instance.level, attr, value)
            instance.level.save()
        
        # Обновляем основные поля перевала
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        return instance 