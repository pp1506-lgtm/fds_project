from django.contrib import admin
from .models import Student

# Register the Student model to enable CRUD in Django admin
admin.site.register(Student)

