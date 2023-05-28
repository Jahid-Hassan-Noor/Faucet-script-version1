from django.db import models
from django.contrib.auth.models import User
from core.models import core_model
from django.contrib.sites.models import Site
import uuid

# Create your models here.

class Profile(core_model):
    shortlink_name = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_api = models.CharField(max_length=100 , null=True , blank=True)

