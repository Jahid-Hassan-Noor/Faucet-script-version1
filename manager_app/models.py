from django.db import models
from core.models import core_model
from home.models import Setting
from django.db.models.signals import post_save
from django.dispatch import receiver
from manager_app.faucetpay import faucetpay_payment
from manager_app.ccpayment import ccpayment
from manager_app.offerwall_manager import offerwall_payment

# Create your models here.

class Shortlink(core_model):
    shortlink_name = models.CharField(max_length=100 , default="Name of the shortlink.")
    shortlink_website = models.CharField(max_length=100 , default="https://fc.lc")
    shortlink_api = models.CharField(max_length=100 , default="Shortlink API key.")
    token_reward = models.FloatField(default=10)
    energy_reward = models.FloatField(default=10)
    max_claim_per_day = models.IntegerField(default=1)

    def __str__(self):
        return self.shortlink_name

class Offerwall(core_model):
    offerwall_name = models.CharField(max_length=100 , default="Name of the offerwall.")
    offerwall_description = models.TextField(default="Write a short description here about the particular offerwall site.")
    is_on = models.BooleanField(default=True)
    offerwall_image_with_extension = models.CharField(max_length=100 , default="Offerwall Image Name with extension (e.g. excentiv.svg).")
    offerwall_iframe_link = models.CharField(max_length=200 , default="Offerwall iframe link.")
    offerwall_secret_key = models.CharField(max_length=100 , default="Offerwall Secret key.")
    offerwall_public_key = models.CharField(max_length=100 , default="Offerwall Public key.")

    def __str__(self):
        return self.offerwall_name

class iFrame_option(core_model):
    option_name = models.CharField(max_length=100, unique=True,)
    your_commission = models.IntegerField(default=10)
    seconds_to_watch = models.IntegerField(default=0)
    token_cost = models.IntegerField(default=0)
    minimum_views = models.IntegerField(default=0)

    def __str__(self):
        return self.option_name

class Window_option(core_model):
    option_name = models.CharField(max_length=100, unique=True,)
    your_commission = models.IntegerField(default=10)
    seconds_to_watch = models.IntegerField(default=0)
    token_cost = models.IntegerField(default=0)
    minimum_views = models.IntegerField(default=0)

    def __str__(self):
        return self.option_name

class Micro_tasks_option(core_model):
    option_name = models.CharField(max_length=100, unique=True,)
    your_commission = models.IntegerField(default=10)
    extra_tokens_per_step = models.IntegerField(default=0)
    exp_per_step = models.IntegerField(default=0)
    token_cost = models.IntegerField(default=0)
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
    
class Browser(models.Model):
    browser_name = models.CharField(max_length=100, default="Name of Browser. Before adding check the name first." )
    is_blocked = models.BooleanField(default=False)

    def __str__(self):
        return self.browser_name
    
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
    currency = models.CharField(max_length=100 , null=True , blank=True)
    amount = models.FloatField(default=0)
    token_amount = models.FloatField(default=0)
    payment_method = models.CharField(max_length=100 , null=True , blank=True)
    request_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"



class Available_currency(core_model):
    is_active = models.BooleanField(default=True)
    title = models.CharField(max_length=100, default="Bitcoin")
    coingecko_id = models.CharField(max_length=100, default="bitcoin" )
    ccpayment_token_id = models.CharField(max_length=100, default="Not_Available_in_Cwallet")
    currency_code = models.CharField(max_length=100, default="btc" )
    currency = models.CharField(max_length=100, default="BTC" )
    token_to_currency = models.FloatField(default=0)
    currency_to_dollar = models.FloatField(default=0)
    faucetpay = models.BooleanField(default=True)
    cwallet = models.BooleanField(default=True)

    def __str__(self):
        return self.title


@receiver( post_save, sender = Payment_request)
def send_payment_request( sender, instance , created , **kwargs):
    try:
        if created:
            instant_withdraw_status_setting = Feature.objects.get( feature_name = "instant_withdraw" )
            instant_withdraw_status = instant_withdraw_status_setting.is_on
            if instant_withdraw_status:
                request_id = instance.uid
                withdraw_request = Payment_request.objects.get( uid = request_id )
                username = withdraw_request.username
                user_uid = withdraw_request.user_uid
                token_amount = withdraw_request.token_amount
                address = withdraw_request.address
                currency_code = withdraw_request.currency_code
                payment_method = withdraw_request.payment_method
                transiction_id = str(withdraw_request.uid)
                amount = float(withdraw_request.amount)
                selected_currency = Available_currency.objects.get(currency_code = currency_code)
                currency = selected_currency.currency
                currency_to_dollar = selected_currency.currency_to_dollar
                token_id = selected_currency.ccpayment_token_id

                        # Instant Withdraw Limit
                instant_withdraw_limit_setting = Setting.objects.get( setting_name = "instant_withdraw_limit" )
                instant_withdraw_limit = float(instant_withdraw_limit_setting.setting_value)

                if instant_withdraw_limit >= amount:

                    if payment_method == "faucetpay":
                        faucetpay_payment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, token_amount, user_uid)
                    if payment_method == "cwallet":
                        ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, user_uid, token_amount, token_id)
                    withdraw_request.delete()
    except Exception as e:
        print(e)




class Deposit_history(core_model):
    user = models.CharField(max_length=100)
    amount = models.FloatField(default=0)
    token_amount = models.IntegerField(default=0)
    currency = models.CharField(max_length=100)
    transaction_id = models.CharField(max_length=200, null = True, blank = True)
    deposit_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"
    

class Deposit_transaction(models.Model):
    transaction_id = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.transaction_id


class Pending_offerwall(core_model):
    username = models.CharField(max_length=100)
    offerwall_name = models.CharField(max_length=100)
    offerwall_points = models.FloatField(default=0)
    other_details = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    message = models.CharField(max_length=100)
    offerwall_claim_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"
    

@receiver( post_save, sender = Pending_offerwall)
def process_pending_offerwall( sender, instance , created , **kwargs):
    try:
        if created:
            offerwall_points_instant_payment_setting = Setting.objects.get( setting_name = "offerwall_points_instant_payment" )
            offerwall_points_instant_payment = float(offerwall_points_instant_payment_setting.setting_value)

            request_id = instance.uid
            pending_offerwall = Pending_offerwall.objects.get( uid = request_id )
            reward = pending_offerwall.offerwall_points
            offerwall_name = pending_offerwall.offerwall_name
            other_details = pending_offerwall.other_details
            title = pending_offerwall.title
            message = pending_offerwall.message
            username = pending_offerwall.username

            if offerwall_points_instant_payment > reward:

                offerwall_payment(username, reward, offerwall_name, other_details, title, message)
                pending_offerwall.delete()

    except Exception as e:
        print(e)


