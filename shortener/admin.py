from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(ShortURL)
class ShortURLAdmin(admin.ModelAdmin):
    list_display = ("id", "short_url", "long_url", "created_at")
    search_fields = ("short_url", "long_url")
    list_filter = ("created_at",)
