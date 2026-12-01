from django.contrib import admin
from .models import LearningCondition, LearningStrategy


@admin.register(LearningCondition)
class LearningConditionAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(LearningStrategy)
class LearningStrategyAdmin(admin.ModelAdmin):
    list_display = ('title', 'condition', 'created_at')
    list_filter = ('condition',)
    search_fields = ('title', 'description')
