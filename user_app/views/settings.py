from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Ads_code, Profile, Setting
from django.contrib.auth.models import User
import requests


@login_required(login_url='login')
def settings(request):

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_username = profile.user
    faucetpay_email = profile.faucetpay_email
    cwallet_email = profile.cwallet_email

    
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
                'cwallet_email' :cwallet_email,
                'settings_left' : settings_left,
                'settings_right' : settings_right,
                'settings_before_pass_reset' : settings_before_pass_reset,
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
def update_cwallet_email(request):
    if request.method == 'POST':
        cwallet_email = request.POST.get('cwallet_email')

            # api_key = 'YOUR_FAUCETPAY_API_KEY'
        # api_key_setting = Setting.objects.get( setting_name = "cwallet_api" )
        # api_key = api_key_setting.setting_value

        # payload = {
        #     'api_key': api_key,
        #     'address': faucetpay_email,
        # }
        # url = 'https://faucetpay.io/api/v1/checkaddress'

        # response = requests.post(url, data=payload)
        # result = response.json()
        # result_status = result['status']
        # result_message = result['message']

        # if result_status == 200:
        #     profile = Profile.objects.get(user = request.user)
        #     user_uid = profile.uid
        #     Profile.objects.filter( uid = user_uid ).update(
        #             faucetpay_email = faucetpay_email ,
        #         )
            
        #     messages.success(request, "Updated Successfully.")

        # else:
        #     messages.warning(request, f"{result_message}")
        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        Profile.objects.filter( uid = user_uid ).update(
                    cwallet_email = cwallet_email ,
                )
        return redirect("settings")
    return redirect("settings")