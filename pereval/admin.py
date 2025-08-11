from django.contrib import admin
from .models import User, Coordinates, Level, Image, Pereval


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'name', 'second_name', 'otc', 'phone']
    search_fields = ['email', 'name', 'second_name']
    list_filter = ['name', 'second_name']


@admin.register(Coordinates)
class CoordinatesAdmin(admin.ModelAdmin):
    list_display = ['latitude', 'longitude', 'height']
    search_fields = ['latitude', 'longitude']


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ['winter', 'summer', 'autumn', 'spring']
    list_filter = ['winter', 'summer', 'autumn', 'spring']


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'pass_obj', 'created']
    list_filter = ['created']
    search_fields = ['title', 'pass_obj__title']


@admin.register(Pereval)
class PerevalAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'status', 'created', 'add_time']
    list_filter = ['status', 'created', 'add_time']
    search_fields = ['title', 'user__name', 'user__email']
    readonly_fields = ['created']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'beauty_title', 'other_titles', 'connect', 'add_time')
        }),
        ('Пользователь', {
            'fields': ('user',)
        }),
        ('Координаты', {
            'fields': ('coordinates',)
        }),
        ('Уровень сложности', {
            'fields': ('level',)
        }),
        ('Статус', {
            'fields': ('status', 'created')
        }),
    )
