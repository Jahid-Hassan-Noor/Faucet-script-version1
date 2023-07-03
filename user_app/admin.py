from django.contrib import admin
from user_app.models import *

class FaucetAdmin(admin.ModelAdmin):
    readonly_fields = ('faucet_claim_time', )

class AutofaucetAdmin(admin.ModelAdmin):
    readonly_fields = ('autofaucet_claim_time', )

class ShortlinkAdmin(admin.ModelAdmin):
    readonly_fields = ('shortlink_claim_time', )

class RpsAdmin(admin.ModelAdmin):
    readonly_fields = ('rps_claim_time', )

class PtcAdmin(admin.ModelAdmin):
    readonly_fields = ('ptc_claim_time', )

class OfferwallAdmin(admin.ModelAdmin):
    readonly_fields = ('offerwall_claim_time', )

class Withdraw_requestAdmin(admin.ModelAdmin):
    readonly_fields = ('request_time', )

# Register your models here.
admin.site.register(Faucet_history, FaucetAdmin),
admin.site.register(Autofaucet_history, AutofaucetAdmin),
admin.site.register(Shortlink_history, ShortlinkAdmin),
admin.site.register(Rps_history, RpsAdmin),
admin.site.register(Offerwall_history, OfferwallAdmin),
admin.site.register(Ptc_history, PtcAdmin),
admin.site.register(Ptc_ad),
admin.site.register(Withdraw_request, Withdraw_requestAdmin),
