from django.db import models
from django.contrib.auth.models import User
from core.models import core_model
from django.contrib.sites.models import Site
import uuid

# Create your models here.

class Shortlink(core_model):
    shortlink_name = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_api = models.CharField(max_length=100 , null=True , blank=True)

    def __str__(self):
        return self.shortlink_name

class Ptc_option(core_model):
    option_name = models.CharField(max_length=100)
    seconds_to_view = models.IntegerField(default=0)
    coin_cost = models.IntegerField(default=0)
    minimum_views = models.IntegerField(default=0)

    def __str__(self):
        return self.option_name
    
class Feature(models.Model):
    feature_name = models.CharField(max_length=100, default="Name of feature. Must be in lowercase." )
    feature_title = models.CharField(max_length=100, default="Title of feature. It will shown in Home features." )
    feature_description = models.TextField(default="Write your Feature description here. It will be shown on the HomePage.")
    feature_icon = models.CharField(max_length=100, default="Icon of the feature." )
    is_on = models.BooleanField(default=True)
    top_ads = models.TextField(default="Top ads")
    bottom_ads = models.TextField(default="Top ads")
    left_ads = models.TextField(default="Top ads")
    right_ads = models.TextField(default="Top ads")

    def __str__(self):
        return self.feature_name