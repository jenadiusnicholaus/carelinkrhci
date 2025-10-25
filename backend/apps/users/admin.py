from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'phone', 'is_active', 'is_verified', 'created_at')
    search_fields = ('email', 'phone')
    list_filter = ('is_active', 'is_verified')
