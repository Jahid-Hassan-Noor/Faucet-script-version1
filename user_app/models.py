from django.db import models
from core.models import core_model


# Create your models here.
class Faucet_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    faucet_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
    
class Autofaucet_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    autofaucet_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"


class Shortlink_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_uid = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"

class Rps_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    rps_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"

class Offerwall_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    offerwall_uid = models.CharField(max_length=100 , null=True , blank=True)
    offerwall_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
    
class Ptc_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    ptc_uid = models.CharField(max_length=100 , null=True , blank=True)
    ptc_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
