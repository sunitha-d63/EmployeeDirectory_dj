# employees/admin.py

from django.contrib import admin
from .models import Department, Employee

# Basic registration of your models with Django admin
admin.site.register(Department)
admin.site.register(Employee)
