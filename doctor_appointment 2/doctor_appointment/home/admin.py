from django.contrib import admin

from home.models import Doctors, Departments

# Register your models here.
admin.site.register(Doctors)
admin.site.register(Departments)