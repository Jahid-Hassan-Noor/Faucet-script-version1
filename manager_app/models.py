from django.db import models
from django.contrib.auth.models import User
from core.models import core_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.sites.models import Site
import uuid
from unixtimestampfield.fields import UnixTimeStampField

# Create your models here.

# class Faucet(models.Model):

