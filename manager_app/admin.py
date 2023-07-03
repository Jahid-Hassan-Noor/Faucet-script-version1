from django.contrib import admin
from manager_app.models import *


class FeatureAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )

class Blocked_ipAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )


# Register your models here.
admin.site.register(Shortlink),
admin.site.register(Ptc_option),
admin.site.register(Feature, FeatureAdmin),
admin.site.register(Blocked_ip, Blocked_ipAdmin),

