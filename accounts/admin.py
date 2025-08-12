from django.contrib import admin

from accounts.models import CustomUser


# Register your models here.

@admin.register(CustomUser)
class UserAdmin(admin.ModelAdmin):
    list_display = ["first_name", 'email', 'country']
    list_filter = ['first_name', 'last_name', 'email']
    ordering = ['-created_at']