from django.contrib import admin
from manager_app.models import *


class FeatureAdmin(admin.ModelAdmin):
    readonly_fields = ('id', )


# Register your models here.
admin.site.register(Shortlink),
admin.site.register(Ptc_option),
admin.site.register(Feature, FeatureAdmin),

