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