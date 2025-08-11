from django.db import models
from django.core.validators import RegexValidator


class User(models.Model):
    """Модель пользователя"""
    email = models.EmailField(unique=True, verbose_name="Email")
    name = models.CharField(max_length=100, verbose_name="Имя")
    second_name = models.CharField(max_length=100, verbose_name="Фамилия")
    otc = models.CharField(max_length=100, verbose_name="Отчество")
    phone = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message="Номер телефона должен быть в формате: '+999999999'. До 15 цифр."
            )
        ],
        verbose_name="Телефон"
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return f"{self.second_name} {self.name} {self.otc}"


class Coordinates(models.Model):
    """Модель координат перевала"""
    latitude = models.DecimalField(
        max_digits=9, 
        decimal_places=4, 
        verbose_name="Широта"
    )
    longitude = models.DecimalField(
        max_digits=9, 
        decimal_places=4, 
        verbose_name="Долгота"
    )
    height = models.IntegerField(verbose_name="Высота")

    class Meta:
        verbose_name = "Координаты"
        verbose_name_plural = "Координаты"

    def __str__(self):
        return f"lat: {self.latitude}, lon: {self.longitude}, height: {self.height}"


class Level(models.Model):
    """Модель уровня сложности перевала"""
    LEVEL_CHOICES = [
        ('', 'Не указано'),
        ('1A', '1А'),
        ('1B', '1Б'),
        ('2A', '2А'),
        ('2B', '2Б'),
        ('3A', '3А'),
        ('3B', '3Б'),
        ('4A', '4А'),
        ('4B', '4Б'),
        ('5A', '5А'),
        ('5B', '5Б'),
        ('6A', '6А'),
        ('6B', '6Б'),
    ]

    winter = models.CharField(
        max_length=2, 
        choices=LEVEL_CHOICES, 
        blank=True, 
        verbose_name="Зима"
    )
    summer = models.CharField(
        max_length=2, 
        choices=LEVEL_CHOICES, 
        blank=True, 
        verbose_name="Лето"
    )
    autumn = models.CharField(
        max_length=2, 
        choices=LEVEL_CHOICES, 
        blank=True, 
        verbose_name="Осень"
    )
    spring = models.CharField(
        max_length=2, 
        choices=LEVEL_CHOICES, 
        blank=True, 
        verbose_name="Весна"
    )

    class Meta:
        verbose_name = "Уровень сложности"
        verbose_name_plural = "Уровни сложности"

    def __str__(self):
        return f"Зима: {self.winter}, Лето: {self.summer}, Осень: {self.autumn}, Весна: {self.spring}"


class Image(models.Model):
    """Модель изображения перевала"""
    title = models.CharField(max_length=255, verbose_name="Название")
    data = models.TextField(verbose_name="Данные изображения (base64)")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    pass_obj = models.ForeignKey(
        'Pereval', 
        on_delete=models.CASCADE, 
        related_name='images',
        verbose_name="Перевал"
    )

    class Meta:
        verbose_name = "Изображение"
        verbose_name_plural = "Изображения"

    def __str__(self):
        return f"{self.title} - {self.pass_obj.title}"


class Pereval(models.Model):
    """Модель перевала"""
    STATUS_CHOICES = [
        ('new', 'Новая заявка'),
        ('pending', 'На рассмотрении'),
        ('accepted', 'Заявка принята'),
        ('rejected', 'Заявка отклонена'),
    ]

    beauty_title = models.CharField(max_length=255, verbose_name="Красивое название")
    title = models.CharField(max_length=255, verbose_name="Название")
    other_titles = models.CharField(max_length=255, blank=True, verbose_name="Другие названия")
    connect = models.CharField(max_length=255, blank=True, verbose_name="Соединение")
    add_time = models.DateTimeField(verbose_name="Время добавления")
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='perevals',
        verbose_name="Пользователь"
    )
    coordinates = models.ForeignKey(
        Coordinates, 
        on_delete=models.CASCADE, 
        related_name='perevals',
        verbose_name="Координаты"
    )
    level = models.ForeignKey(
        Level, 
        on_delete=models.CASCADE, 
        related_name='perevals',
        verbose_name="Уровень сложности"
    )
    
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='new',
        verbose_name="Статус"
    )
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Перевал"
        verbose_name_plural = "Перевалы"
        ordering = ['-created']

    def __str__(self):
        return f"{self.title} - {self.user.name} ({self.status})"
