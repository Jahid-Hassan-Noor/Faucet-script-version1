from django.contrib import admin
from user_app.models import *

class Manual_faucetAdmin(admin.ModelAdmin):
    readonly_fields = ('manual_faucet_claim_time', )

class Auto_faucetAdmin(admin.ModelAdmin):
    readonly_fields = ('auto_faucet_claim_time', )

class Short_faucetAdmin(admin.ModelAdmin):
    readonly_fields = ('short_faucet_claim_time', )

class ShortlinkAdmin(admin.ModelAdmin):
    readonly_fields = ('shortlink_claim_time', )

class RpsAdmin(admin.ModelAdmin):
    readonly_fields = ('rps_claim_time', )

class PtcAdmin(admin.ModelAdmin):
    readonly_fields = ('ptc_claim_time', )

class OfferwallAdmin(admin.ModelAdmin):
    readonly_fields = ('offerwall_claim_time', )


# Register your models here.
admin.site.register(Manual_faucet_history, Manual_faucetAdmin),
admin.site.register(Auto_faucet_history, Auto_faucetAdmin),
admin.site.register(Short_faucet_history, Short_faucetAdmin),
admin.site.register(Shortlink_history, ShortlinkAdmin),
admin.site.register(Rps_history, RpsAdmin),
admin.site.register(Offerwall_history, OfferwallAdmin),
admin.site.register(Ptc_history, PtcAdmin),
admin.site.register(Ptc_ad),
admin.site.register(Wallet),
