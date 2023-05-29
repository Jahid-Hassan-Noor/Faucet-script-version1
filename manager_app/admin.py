from django.contrib import admin
from manager_app.models import *


# class ShortlinkAdmin(admin.ModelAdmin):
#     readonly_fields = ('shortlink_claim_time', )


# Register your models here.
admin.site.register(Shortlink),
admin.site.register(Ptc_option),

