from django.contrib import admin
from .models import Page

# Register your models here.

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'created', 'updated')
    list_filter = ('created', 'updated')
    search_fields = ('title', 'content')
    ordering = ('order', 'title')


