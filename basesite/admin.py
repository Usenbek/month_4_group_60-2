from django.contrib import admin

from .models import Tovar, Category
# Register your models here.
admin.site.register(Tovar)
admin.site.register(Category)