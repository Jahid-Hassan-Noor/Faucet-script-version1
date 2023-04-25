from django.db import models
from django.contrib.auth.models import User
from core.models import core_model
from django.db.models.signals import post_save
from django.dispatch import receiver
import uuid
from core.emails import send_account_activation_email

# Create your models here.

class Profile(core_model):
    user = models.OneToOneField(User, on_delete=models.CASCADE , related_name="profile")
    balance = models.FloatField(max_length=20 , default=0, blank=True, null=True)
    dep_balance = models.FloatField(max_length=20 , default=0 , blank=True, null=True)
    energy = models.FloatField(max_length=20 , default=0 , blank=True, null=True)
    total_refferals = models.IntegerField(default=0 , blank=True, null=True)
    level = models.IntegerField(default=0 , blank=True, null=True)
    exp = models.IntegerField(default=0 , blank=True, null=True)
    ip_address = models.CharField( max_length=100 , null=True , blank=True )
    refferal_link = models.CharField( max_length=100 , null=True , blank=True )
    reffered_by = models.CharField( max_length=100 , null=True , blank=True )
    is_email_verified = models.BooleanField(default=False)
    email_token = models.CharField(max_length=100 , null=True , blank=True)


@receiver(post_save, sender = User)
def send_email_token(sender, instance , created , **kwargs):
    try:
        if created:
            email_token = str(uuid.uuid4())
            Profile.objects.create(user = instance , email_token = email_token)
            email = instance.email
            send_account_activation_email(email , email_token)

    except Exception as e:
        print(e)