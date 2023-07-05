from django.contrib import admin
from manager_app.models import *


class FeatureAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )

class Blocked_ipAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )

class Payment_requestAdmin(admin.ModelAdmin):
    readonly_fields = ('request_time', )

class Available_currencyAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )


# Register your models here.
admin.site.register(Shortlink),
admin.site.register(Ptc_option),
admin.site.register(Feature, FeatureAdmin),
admin.site.register(Blocked_ip, Blocked_ipAdmin),
admin.site.register(Payment_request, Payment_requestAdmin),
admin.site.register(Available_currency, Available_currencyAdmin),
