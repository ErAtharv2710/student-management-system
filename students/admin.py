from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number')
    search_fields = ['full_name', 'email', 'phone_number']
    list_filter = ['full_name', 'email', 'phone_number']
