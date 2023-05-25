from django.contrib import admin
from django.contrib.admin import AdminSite
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from .models import *
from django.contrib.sites.models import Site

# Register your models here.

User = get_user_model()

def has_superuser_permission(request):
    return request.user.is_active and request.user.is_superuser

# Only superuser can access root admin site (default)
admin.site.has_permission = has_superuser_permission

# class ProfileAdmin(admin.ModelAdmin):
#     readonly_fields = ('last_faucet_claim',)

class SettingAdmin(admin.ModelAdmin):
    readonly_fields = ('id',)


# admin.site.register(Profile, ProfileAdmin)
admin.site.register(Profile)
admin.site.register(Setting, SettingAdmin)
