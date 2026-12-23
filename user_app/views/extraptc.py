from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse
from home.models import Profile, Setting
from manager_app.models import Feature
from user_app.models import Ptc_history
from notifications.models import *
from hashlib import md5
import requests
from user_app.views.views_common_functions import get_ip_address
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.timezone import now
from datetime import timedelta
from django.contrib.auth.models import User



def request_with_bearer(url, token):
    try:
        headers = {'Authorization': f'Bearer {token}'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return None






@login_required(login_url='login')
def extraptc(request):
    profile = Profile.objects.get(user = request.user)
    username = profile.uid
    user_ip = get_ip_address(request)
    
    # Getting Settings
    feature = Feature.objects.get( feature_name = "ptc" )

    if not feature.is_on:
        context = {
            'feature': feature,
        }
    
    else:
        offerwallme_status_setting = Setting.objects.get( setting_name = "offerwallme_status" )
        offerwallme_ptcapi_setting = Setting.objects.get( setting_name = "offerwallme_ptcapi" )
        offerwallme_api_key_setting = Setting.objects.get( setting_name = "offerwallme_api_key" )
        bitcotasks_status_setting = Setting.objects.get( setting_name = "bitcotasks_status" )
        bitcotasks_ptcapi_setting = Setting.objects.get( setting_name = "bitcotasks_ptcapi" )
        bitcotasks_api_key_setting = Setting.objects.get( setting_name = "bitcotasks_api_key" )
        

        # Converting Settings Value 
        offerwallme_status = offerwallme_status_setting.setting_value
        offerwallme_ptcapi = offerwallme_ptcapi_setting.setting_value
        offerwallme_api_key = offerwallme_api_key_setting.setting_value
        bitcotasks_status = bitcotasks_status_setting.setting_value
        bitcotasks_ptcapi = bitcotasks_ptcapi_setting.setting_value
        bitcotasks_api_key = bitcotasks_api_key_setting.setting_value


        ptc_ads = []
        total_rewards = 0
        ad_count = 0

        # Offers4Crypto API
        if offerwallme_status == "on":
            url = f"https://offerwall.me/api.php?api={offerwallme_api_key}&id={username}&ip={user_ip}&token={offerwallme_ptcapi}"
            response = request_with_bearer(url, offerwallme_api_key)

            if response and response.get("status") == 200:
                data = response["data"]
                ad_count += len(data)
                for ad in data:
                    reward = float(ad["reward"].replace(',', ''))
                    total_rewards += reward
                ptc_ads.extend(data)

        # Bitcotasks API
        if bitcotasks_status == "on":
            url = f"https://bitcotasks.com/api/{bitcotasks_api_key}/{username}/{user_ip}"
            response = request_with_bearer(url, bitcotasks_ptcapi)
            print(f"Bitcotasks API Response: {response}")

            #                             #Create new notification
            # create_new_notification = Notification( 
            #     sender = "Admin",
            #     username = "Soul",
            #     title = "Offerwall.me API Response",
            #     message = response,
            #     )
            # create_new_notification.save()

            if response and response.get("status") == 200:
                data = response["data"]
                ad_count += len(data)
                total_rewards += sum(round(float(ad["reward"]), 2) for ad in data)
                ptc_ads.extend(data)

        ptc_ads.sort(key=lambda x: x["reward"], reverse=True)

        context = {
            'feature': feature,
            'ptc_ads': ptc_ads,
            'total_reward': round(total_rewards, 2),
            'total_ptcs': ad_count,
        }

    return render(request , "user/extraptc.html", context )








@csrf_exempt
def bitcotasks_callback(request):
    # Parse request data
    username = request.GET.get('subId') or request.POST.get('subId')
    transaction_id = request.GET.get('transId') or request.POST.get('transId')
    reward = request.GET.get('reward') or request.POST.get('reward')
    action = request.GET.get('status') or request.POST.get('status')
    user_ip = request.GET.get('userIp') or request.POST.get('userIp', '0.0.0.0')
    signature = request.GET.get('signature') or request.POST.get('signature')


                            #Create new notification
    create_new_notification = Notification( 
        sender = "Admin",
        username = "Soul",
        title = "Bitcotaks API Response",
        message = f"Username: {username}, Transaction ID: {transaction_id}, Reward: {reward}, Action: {action}, User IP: {user_ip}, Signature: {signature}",
        )
    create_new_notification.save()

    user = User.objects.get(username = username)
    profile = Profile.objects.get(user = user)
    user_uid = profile.uid
    username = user.username
    user_balance = profile.balance
    user_exp = profile.exp

    # Getting Settings
    bitcotasks_ptcapi_setting = Setting.objects.get( setting_name = "bitcotasks_ptcapi" )
    bitcotasks_api_key_setting = Setting.objects.get( setting_name = "bitcotasks_api_key" )
    extraptc_currency_rate_setting = Setting.objects.get( setting_name = "extraptc_currency_rate" )
    extraptc_exp_setting = Setting.objects.get( setting_name = "extraptc_exp" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

    # Converting Settings Value
    bitcotasks_ptcapi = bitcotasks_ptcapi_setting.setting_value
    bitcotasks_api_key = bitcotasks_api_key_setting.setting_value
    extraptc_currency_rate = extraptc_currency_rate_setting.setting_value
    secret = bitcotasks_api_key

    if not extraptc_currency_rate:
        create_new_notification = Error_notification( 
                subject = "Error in Extra PTC Bitcotasks",
                error_message = "Currency rate not set",
                )
        create_new_notification.save()
        return HttpResponse("ERROR: Currency rate not set")
    currency_rate = float(extraptc_currency_rate)
    extraptc_exp = int(extraptc_exp_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)

    

    if not all([username, transaction_id, reward, signature]):
        return HttpResponse("Missing parameters")

    # Signature check
    expected_signature = md5((username + transaction_id + reward + secret).encode()).hexdigest()
    if signature != expected_signature:
        return HttpResponse("ERROR: Signature doesn't match")

    reward = float(reward) * currency_rate
    action = int(action)

    # Check for duplicate
    if Ptc_history.objects.filter(ptc_uid = transaction_id).exists():
        return HttpResponse("DUP")

    if action == 2:
        # Cancel/reverse reward
        update_user_balance = user_balance - reward
        Profile.objects.filter( uid = user_uid ).update(  
                balance = update_user_balance,
            )
        
        title = "Chargeback !!!"
        message = "Extra PTC claim was unsuccessful. Bitcotasks Charged you back."

                    #Create new notification
        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()

        Ptc_history.objects.create(
            user_uid = user_uid,
            ptc_uid = transaction_id,
            status = 'Chargeback',
            ptc_type = 'Extra PTC',
        )
        return HttpResponse("ok")

    else:

        update_user_balance = user_balance + reward
        update_user_exp = user_exp + extraptc_exp
        updated_total_tokens = str(website_total_tokens_claimed + reward)

        Profile.objects.filter( uid = user_uid ).update(  
            balance = update_user_balance,
            exp = update_user_exp,
        )

                #Create new notification
        title = "Congratulations !!!"
        message = f"Extra PTC claimed successfully(Bitcotasks). {reward} Tokens have been added to your account."

        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()


        Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
            setting_value = updated_total_tokens
        )

        Ptc_history.objects.create(
                user_uid = user_uid,
                ptc_uid = transaction_id,
                status = 'Success',
                ptc_type = 'Extra PTC',
            )

    return HttpResponse("ok")




# https://coindoog.com/user/offerwallme_callback


@csrf_exempt
def exofferwallme(request):
        # Parse request
    username = request.GET.get('subId') or request.POST.get('subId')
    transaction_id = request.GET.get('transId') or request.POST.get('transId')
    reward = request.GET.get('reward') or request.POST.get('reward')
    action = request.GET.get('status') or request.POST.get('status')
    user_ip = request.GET.get('userIp') or request.POST.get('userIp', '0.0.0.0')
    signature = request.GET.get('signature') or request.POST.get('signature')

                            #Create new notification
    create_new_notification = Notification( 
        sender = "Admin",
        username = "Soul",
        title = "Offerwall.me API Response",
        message = f"Username: {username}, Transaction ID: {transaction_id}, Reward: {reward}, Action: {action}, User IP: {user_ip}, Signature: {signature}",
        )
    create_new_notification.save()

    user = User.objects.get(username = username)
    profile = Profile.objects.get(user = user)
    user_uid = profile.uid
    username = user.username
    user_balance = profile.balance
    user_exp = profile.exp

    # Getting Settings
    offerwallme_secret_key_setting = Setting.objects.get( setting_name = "offerwallme_secret_key" )
    extraptc_currency_rate_setting = Setting.objects.get( setting_name = "extraptc_currency_rate" )    
    extraptc_exp_setting = Setting.objects.get( setting_name = "extraptc_exp" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

    # Converting Settings Value 
    offerwallme_secret_key = offerwallme_secret_key_setting.setting_value
    extraptc_currency_rate = extraptc_currency_rate_setting.setting_value
    secret = offerwallme_secret_key

    if not extraptc_currency_rate:
        create_new_notification = Error_notification( 
                subject = "Error in Extra PTC Bitcotasks",
                error_message = "Currency rate not set",
                )
        create_new_notification.save()
        return HttpResponse("ERROR: Currency rate not set")
    currency_rate = float(extraptc_currency_rate)
    extraptc_exp = int(extraptc_exp_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)



    if not all([username, transaction_id, reward, signature]):
        return HttpResponse("Missing parameters")

    # Signature check
    expected_signature = md5((username + transaction_id + reward + secret).encode()).hexdigest()
    if signature != expected_signature:
        return HttpResponse("ERROR: Signature doesn't match")

    reward = float(reward) * currency_rate
    action = int(action)

    # Check for duplicate
    if Ptc_history.objects.filter(ptc_uid = transaction_id).exists():
        return HttpResponse("DUP")

    if action == 2:
        # Cancel/reverse reward
        update_user_balance = user_balance - reward
        Profile.objects.filter( uid = user_uid ).update(  
                balance = update_user_balance,
            )
        
        title = "Chargeback !!!"
        message = "Extra PTC claim was unsuccessful. Offerwallme Charged you back."

                    #Create new notification
        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()

        Ptc_history.objects.create(
            user_uid = user_uid,
            ptc_uid = transaction_id,
            status = 'Chargeback',
            ptc_type = 'Extra PTC',
        )
        return HttpResponse("ok")

    else:
        update_user_balance = user_balance + reward
        update_user_exp = user_exp + extraptc_exp
        updated_total_tokens = str(website_total_tokens_claimed + reward)

        Profile.objects.filter( uid = user_uid ).update(  
            balance = update_user_balance,
            exp = update_user_exp,
        )

                #Create new notification
        title = "Congratulations !!!"
        message = f"Extra PTC claimed successfully(Offerwallme). {reward} Tokens have been added to your account."

        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()


        Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
            setting_value = updated_total_tokens
        )

        Ptc_history.objects.create(
                user_uid = user_uid,
                ptc_uid = transaction_id,
                status = 'Success',
                ptc_type = 'Extra PTC',
            )

    return HttpResponse("Success")  # Return a success response






