from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Ads_code, Profile, Setting
from django.contrib.auth.models import User
import requests
import json
import hashlib
import time
from core.emails import send_account_activation_email
from django.contrib.sites.models import Site



@login_required(login_url='login')
def settings(request):

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_username = profile.user
    faucetpay_email = profile.faucetpay_email
    cwallet_id = profile.cwallet_id
    is_email_verified = profile.is_email_verified

    
        # Getting Ad-Codes
    settings_left_setting = Ads_code.objects.get( code_tag = "settings_left" )
    settings_right_setting = Ads_code.objects.get( code_tag = "settings_right" )
    settings_before_pass_reset_setting = Ads_code.objects.get( code_tag = "settings_before_pass_reset" )

                
        # Ads-Codes 
    settings_left = settings_left_setting.ads_code
    settings_right = settings_right_setting.ads_code
    settings_before_pass_reset = settings_before_pass_reset_setting.ads_code

        # Sending user data by context  
    context = { 
                'faucetpay_email' :faucetpay_email,
                'cwallet_id' : cwallet_id,
                'settings_left' : settings_left,
                'settings_right' : settings_right,
                'settings_before_pass_reset' : settings_before_pass_reset,
                'is_email_verified' : is_email_verified,
               }


    if request.method == 'POST':
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')


        User.objects.filter(username = user_username).update(
            first_name = first_name,
            last_name = last_name,
        )
        messages.success(request, "Account Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/settings.html",  context)

@login_required(login_url='login')
def update_faucetpay_email(request):
    if request.method == 'POST':
        faucetpay_email = request.POST.get('faucetpay_email')

            # api_key = 'YOUR_FAUCETPAY_API_KEY'
        api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
        api_key = api_key_setting.setting_value

        payload = {
            'api_key': api_key,
            'address': faucetpay_email,
        }
        url = 'https://faucetpay.io/api/v1/checkaddress'

        response = requests.post(url, data=payload)
        result = response.json()
        result_status = result['status']
        result_message = result['message']

        if result_status == 200:
            profile = Profile.objects.get(user = request.user)
            user_uid = profile.uid
            Profile.objects.filter( uid = user_uid ).update(
                    faucetpay_email = faucetpay_email ,
                )
            
            messages.success(request, "Updated Successfully.")

        else:
            messages.warning(request, f"{result_message}")
        return redirect("settings")
    return redirect("settings")

@login_required(login_url='login')
def update_cwallet_id(request):
    if request.method == 'POST':
        cwallet_id = request.POST.get('cwallet_id')

        ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )
        ccpayment_app_id = ccpayment_app_id_setting.setting_value
        appId = ccpayment_app_id
        ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
        ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
        appSecret = ccpayment_app_secret
        timestamp = str(int(time.time()))

        payload = {
            'c_id': cwallet_id,
        }
        url = 'https://admin.ccpayment.com/ccpayment/v1/check/user'

        json_payload = json.dumps(payload)
        data_str = appId + appSecret + timestamp + json_payload
        hashed_string = hashlib.sha256(data_str.encode('utf-8')).hexdigest()
        url = "https://admin.ccpayment.com/ccpayment/v1/check/user"

        headers = {
            "Content-Type": "application/json",
            "Appid": appId,
            "Timestamp": timestamp,
            "Sign": hashed_string,
        }

        response = requests.post(
            url,
            headers=headers,
            data=json_payload
        )
        result = response.json()
        result_status = result['code']
        result_message = result['msg']

        if result_status == 10000:
            profile = Profile.objects.get(user = request.user)
            user_uid = profile.uid
            Profile.objects.filter( uid = user_uid ).update(
                    cwallet_id = cwallet_id ,
                )
            
            messages.success(request, f"Updated Successfully.")

        else:
            messages.warning(request, f"{result_message}")
            return redirect("settings")
    return redirect("settings")


@login_required(login_url='login')
def verify_email(request):
    profile = Profile.objects.get(user = request.user)
    user = User.objects.get(username = profile)
    email = user.email
    email_token = profile.email_token
    current_site = Site.objects.get_current()
    try:
        send_account_activation_email(email, email_token, current_site)
    except Exception as e:
        print(e)
    messages.success(request, f"Email verification link sent to {email}. Check your inbox.")
    return redirect("settings")