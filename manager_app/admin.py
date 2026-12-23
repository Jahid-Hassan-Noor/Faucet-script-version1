from django.contrib import admin
from manager_app.models import *


class ShortlinkAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )

class FeatureAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )

class Blocked_ipAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )

class Payment_requestAdmin(admin.ModelAdmin):
    readonly_fields = ('request_time', )

class Available_currencyAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )

class Auto_faucet_frequencyAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )

class Auto_faucet_boostAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', )

class Deposit_historyAdmin(admin.ModelAdmin):
    readonly_fields = ('uid', 'deposit_time', )

class OfferwallAdmin(admin.ModelAdmin):
    readonly_fields = ('offerwall_claim_time', )

# Register your models here.
admin.site.register(Shortlink, ShortlinkAdmin),
admin.site.register(Offerwall),
admin.site.register(iFrame_option),
admin.site.register(Window_option),
admin.site.register(Micro_tasks_option),
admin.site.register(Browser),
admin.site.register(Feature, FeatureAdmin),
admin.site.register(Blocked_ip, Blocked_ipAdmin),
admin.site.register(Payment_request, Payment_requestAdmin),
admin.site.register(Deposit_history, Deposit_historyAdmin),
admin.site.register(Available_currency, Available_currencyAdmin),
admin.site.register(Pending_offerwall, OfferwallAdmin),

