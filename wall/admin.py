from django.contrib import admin

from .models import Message

# Register your models here.

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("name", "content", "created_at")
    search_fields = ("name", "content")
    ordering = ("-created_at", )
