from django.contrib import admin
from faucetpay.models import *

# Register your models here.
class CurrencyAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )


admin.site.register(Currency, CurrencyAdmin),