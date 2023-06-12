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
    option_name = models.CharField(max_length=100, unique=True,)
    your_commission = models.IntegerField(default=10)
    seconds_to_watch = models.IntegerField(default=0)
    coin_cost = models.FloatField(default=0)
    minimum_views = models.IntegerField(default=0)

    def __str__(self):
        return self.option_name
    
class Feature(models.Model):
    feature_name = models.CharField(max_length=100, default="Name of feature. Must be in lowercase." )
    feature_title = models.CharField(max_length=100, default="Title of feature. It will shown in Home features." )
    feature_description = models.TextField(default="Write your Feature description here. It will be shown on the HomePage.")
    feature_icon = models.CharField(max_length=100, default="Icon of the feature." )
    is_on = models.BooleanField(default=True)
    top_ads = models.TextField(blank=True, null=True)
    bottom_ads = models.TextField(blank=True, null=True)
    left_ads = models.TextField(blank=True, null=True)
    right_ads = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.feature_name
    
class History_of_graph(core_model):
    date = models.DateField(default= 2023-6-10)
    faucet_claims = models.IntegerField(default=0)
    autofaucet_claims = models.IntegerField(default=0)
    ptc_claims = models.IntegerField(default=0)
    shortlink_claims = models.IntegerField(default=0)
    rps_claims = models.IntegerField(default=0)
    offerwall_claims = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.date}"
