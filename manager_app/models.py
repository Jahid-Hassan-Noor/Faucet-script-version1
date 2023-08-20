from django.db import models
from core.models import core_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from manager_app.faucetpay import faucetpay_payment
from manager_app.ccpayment import ccpayment

# Create your models here.

class Shortlink(core_model):
    shortlink_name = models.CharField(max_length=100 , default="Name the shortlink.")
    shortlink_website_with_api_link = models.CharField(max_length=100 , default="https://fc.lc/api?api={api_token}&url={long_url}")
    shortlink_api = models.CharField(max_length=150 , default="Shortlink API key.")
    token_reward = models.FloatField(default=10)
    energy_reward = models.FloatField(default=10)

    def __str__(self):
        return self.shortlink_name

class Offerwall(core_model):
    offerwall_name = models.CharField(max_length=100 , default="Name the shortlink.")
    is_on = models.BooleanField(default=True)
    offerwall_api_key = models.CharField(max_length=100 , default="https://fc.lc/api?api={api_token}&url={long_url}")
    offerwall_secrete_key = models.CharField(max_length=150 , default="Shortlink API key.")
    token_reward = models.FloatField(default=10)
    energy_reward = models.FloatField(default=10)

    def __str__(self):
        return self.offerwall_name

class Ptc_option(core_model):
    option_name = models.CharField(max_length=100, unique=True,)
    your_commission = models.IntegerField(default=10)
    seconds_to_watch = models.IntegerField(default=0)
    token_cost = models.FloatField(default=0)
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
    
class Blocked_ip(models.Model):
    ip_address = models.CharField(max_length=100, blank=True, null=True)
    block_reason = models.CharField(max_length=100, default="Blocked by Admin." )

    def __str__(self):
        return self.ip_address
    

class Payment_request(core_model):
    username = models.CharField(max_length=100 , null=True , blank=True)
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    wallet_uid = models.CharField(max_length=100 , null=True , blank=True)
    address = models.CharField(max_length=150 , null=True , blank=True)
    currency_code = models.CharField(max_length=100 , null=True , blank=True)
    amount = models.FloatField(default=0)
    payment_method = models.CharField(max_length=100 , null=True , blank=True)
    request_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"



class Available_currency(core_model):
    is_active = models.BooleanField(default=True)
    title = models.CharField(max_length=100, default="Bitcoin")
    minimum_withdraw = models.FloatField(default=0)
    coingecko_id = models.CharField(max_length=100, default="bitcoin" )
    ccpayment_token_id = models.CharField(max_length=100, default="Not_Available_in_Cwallet")
    currency_code = models.CharField(max_length=100, default="btc" )
    currency = models.CharField(max_length=100, default="BTC" )
    token_to_currency = models.FloatField(default=0)
    currency_to_dollar = models.FloatField(default=0)

    def __str__(self):
        return self.title

class Auto_faucet_frequency(core_model):
    time = models.IntegerField(default=0)
    frequency_bonus = models.FloatField(default=0)

    def __str__(self):
        return f"{self.time}"

class Auto_faucet_boost(core_model):

    boost = models.FloatField(default=0)
    boost_charge = models.FloatField(default=0)

    def __str__(self):
        return f"{self.boost}"

    
@receiver( post_save, sender = Payment_request)
def send_payment( sender, instance , created , **kwargs):
    try:
        if created:
            instant_withdraw_status_setting = Feature.objects.get( feature_name = "instant_withdraw" )
            instant_withdraw_status = instant_withdraw_status_setting.is_on
            if instant_withdraw_status:
                request_id = instance.uid
                withdraw_request = Payment_request.objects.get( uid = request_id )
                username = withdraw_request.username
                wallet_uid = withdraw_request.wallet_uid
                address = withdraw_request.address
                currency_code = withdraw_request.currency_code
                payment_method = withdraw_request.payment_method
                selected_currency = Available_currency.objects.get(currency_code = currency_code)
                currency = selected_currency.currency
                currency_to_dollar = selected_currency.currency_to_dollar
                token_id = selected_currency.ccpayment_token_id
                transiction_id = str(withdraw_request.uid)
                amount = float(withdraw_request.amount)
                if payment_method == "faucetpay":
                    faucetpay_payment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, wallet_uid)
                if payment_method == "cwallet":
                    ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, wallet_uid, token_id)
                withdraw_request.delete()
    except Exception as e:
        print(e)