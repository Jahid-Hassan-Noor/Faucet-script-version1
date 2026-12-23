from django.contrib import admin
from user_app.models import *

class ShareAdmin(admin.ModelAdmin):
    readonly_fields = ('share_bought_at', )

class FaucetAdmin(admin.ModelAdmin):
    readonly_fields = ('faucet_claim_time', )

class ShortlinkAdmin(admin.ModelAdmin):
    readonly_fields = ('shortlink_claim_time', )

class RpsAdmin(admin.ModelAdmin):
    readonly_fields = ('rps_claim_time', )

class Ptc_historyAdmin(admin.ModelAdmin):
    readonly_fields = ('ptc_claim_time', )

# class Ptc_holdAdmin(admin.ModelAdmin):
#     readonly_fields = ('ptc_claim_time', )

class MT_submissionAdmin(admin.ModelAdmin):
    readonly_fields = ('submission_time', )

class MT_historyAdmin(admin.ModelAdmin):
    readonly_fields = ('mt_claim_time', )

class Lottery_historyAdmin(admin.ModelAdmin):
    readonly_fields = ('lottery_draw_time', )

class Lottery_ticketAdmin(admin.ModelAdmin):
    readonly_fields = ('ticket_bought_time', )

class OfferwallAdmin(admin.ModelAdmin):
    readonly_fields = ('offerwall_claim_time', )

class Invalid_faucet_claimAdmin(admin.ModelAdmin):
    readonly_fields = ('claim_time', )


# Register your models here.
admin.site.register(Share, ShareAdmin),
admin.site.register(Faucet_history, FaucetAdmin),
admin.site.register(Shortlink_history, ShortlinkAdmin),
admin.site.register(Shortlink_hash),
admin.site.register(Rps_history, RpsAdmin),
admin.site.register(Offerwall_history, OfferwallAdmin),
admin.site.register(Ptc_ad),
admin.site.register(Ptc_history, Ptc_historyAdmin),
# admin.site.register(Ptc_hold, Ptc_holdAdmin),
admin.site.register(Micro_task),
admin.site.register(MT_submission, MT_submissionAdmin),
# admin.site.register(MT_history),
admin.site.register(MT_history, MT_historyAdmin),
admin.site.register(Lottery_history, Lottery_historyAdmin),
admin.site.register(Lottery_ticket, Lottery_ticketAdmin),
admin.site.register(Invalid_faucet_claim, Invalid_faucet_claimAdmin),
