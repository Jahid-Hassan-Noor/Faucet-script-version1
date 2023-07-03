from django.db import models
from core.models import core_model

# Create your models here.

class Currency(core_model):
    title = models.CharField(max_length=100, default="bitcoin")
    shortform = models.CharField(max_length=100, default="btc" )
    currency_code = models.CharField(max_length=100, default="BTC" )

    def __str__(self):
        return self.title