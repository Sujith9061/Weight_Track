from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import WeightEntry

@admin.register(WeightEntry)
class WeightEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'weight', 'date')
    list_filter = ('user', 'date')
