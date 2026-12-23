from django.shortcuts import render,redirect
from django.contrib import messages
import requests
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from home.models import Profile, Setting
from manager_app.models import Deposit_history
from django.contrib.auth.models import User
from django.contrib.sites.models import Site
from user_app.views.views_common_functions import convert_userdata_in_MK
from django.views.decorators.csrf import csrf_exempt


@login_required(login_url='login')
def deposit(request):

    # Getting User data from database
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user = User.objects.get(username = request.user)
    username = user.username
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance

        # token_to_dollar = 'YOUR_FAUCETPAY_API_KEY'
    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )    
    faucetpay_merchant_username_setting = Setting.objects.get( setting_name = "faucetpay_merchant_username" )
    minimum_deposit_setting = Setting.objects.get( setting_name = "minimum_deposit" )
    faucetpay_merchant_username = faucetpay_merchant_username_setting.setting_value
    minimum_deposit = int(minimum_deposit_setting.setting_value)
    current_site = Site.objects.get_current()
    token_to_dollar = token_to_dollar_setting.setting_value
    dollar_to_tokens = int(1/float(token_to_dollar))


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)



    # Sending user data by context  
    context = { 
                'balance' : balance,
                'username' : username,
                'faucetpay_merchant_username' : faucetpay_merchant_username,
                'user_uid' : user_uid,
                'advertiser_balance' : advertiser_balance,
                'dollar_to_tokens' : dollar_to_tokens,
                'minimum_deposit' : minimum_deposit,
                'current_site' : current_site,
               }


    return render(request , "user/deposit.html" , context)


@csrf_exempt
def deposit_callback(request):
    if request.method == 'POST':
        token = request.POST.get('token')
        if token != None:
            response = requests.get(f'https://faucetpay.io/merchant/get-payment/{token}')
            validate = response.json()

            valid = validate['valid']
            merchant_username = validate['merchant_username']
            custom = validate['custom']
            amount1 = validate['amount1']
            amount2 = float(amount1)
            amountx = int(amount2)
            currency1 = validate['currency1']
            transaction_id = validate['transaction_id']


            # Getting User data from database
            profile = Profile.objects.get(uid = custom)
            user = User.objects.get(username = profile)
            username = user.username
            total_deposit = profile.total_deposit
            user_advertiser_balance = profile.advertiser_balance

            faucetpay_merchant_username_setting = Setting.objects.get( setting_name = "faucetpay_merchant_username" )
            token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" ) 
            faucetpay_merchant_username = faucetpay_merchant_username_setting.setting_value
            token_to_dollar = token_to_dollar_setting.setting_value
            dollar_to_tokens = int(1/float(token_to_dollar))
            token_amount = dollar_to_tokens*amountx
            updated_advertiser_balance = int(token_amount + int(user_advertiser_balance))
            updated_total_deposit = int(amountx + total_deposit)


            if valid and (merchant_username == faucetpay_merchant_username):
                depo = Deposit_history( 
                        user = username,
                        currency = currency1,
                        amount = float(amount1),
                        token_amount = token_amount,
                        transaction_id = transaction_id,
                    )
                depo.save()
                Profile.objects.filter( uid = custom ).update(  

                    advertiser_balance = updated_advertiser_balance,
                    total_deposit = updated_total_deposit,
                )

    return JsonResponse({'status': 'success'})




def deposit_failed(request):
    messages.error(request, "Sorry, Something went wrong. Deposit wasn't successfull.")
    return redirect("dashboard")

def deposit_successfull(request):
    messages.success(request, "Congratulations!!! Deposit was successfull. Tokens have been added to your Advertiser Balance.")
    return redirect("dashboard")