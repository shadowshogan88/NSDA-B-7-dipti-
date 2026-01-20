from django.contrib import admin
from myApp.models import *

# admin.site.register(AuthUserModel)

@admin.register(AuthUserModel)
class AuthUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'full_name', 'email', 'is_active', 'is_staff')
    search_fields = ('username', 'full_name', 'email')
