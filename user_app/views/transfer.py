from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Profile, Ads_code, Setting
from user_app.views.views_common_functions import convert_userdata_in_MK
from datetime import datetime, timedelta
from django.db import transaction
from django.db.models import F
import math


@login_required(login_url='login')
def transfer(request):
    profile = Profile.objects.get(user = request.user)

    # Getting User data from database
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance

        # Getting Ad-Codes
    deposit_left_setting = Ads_code.objects.get( code_tag = "deposit_left" )
    deposit_right_setting = Ads_code.objects.get( code_tag = "deposit_right" )

                
        # Ads-Codes 
    deposit_left = deposit_left_setting.ads_code
    deposit_right = deposit_right_setting.ads_code


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)



    # Sending user data by context  
    context = { 
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
                'deposit_left' : deposit_left,
                'deposit_right' : deposit_right,
               }

    if request.method == 'POST':

        user_uid = profile.uid
        transfer_token_amount = request.POST.get('transfer-token-amount')

        try:
            transfer_token_amount_int = float(transfer_token_amount)
        except (TypeError, ValueError):
            messages.warning(request, "Enter a valid number, Not any letter.")
            return HttpResponseRedirect(request.path_info)

        if not math.isfinite(transfer_token_amount_int):
            messages.warning(request, "Enter a valid finite transfer amount.")
            return HttpResponseRedirect(request.path_info)

        if transfer_token_amount_int < 0:
            time_now = datetime.now()
            lock_profile_faucet_setting = Setting.objects.get(setting_name="lock_profile_faucet")
            lock_profile_faucet = int(lock_profile_faucet_setting.setting_value)
            future_time = time_now + timedelta(hours=lock_profile_faucet)
            Profile.objects.filter(uid=user_uid).update(profile_lock_until=future_time)
            messages.warning(request, f"Enter a valid number. Your Account is locked for {lock_profile_faucet} hours. Negative number is not allowed and it could ban your account.")
            return HttpResponseRedirect(request.path_info)

        if transfer_token_amount_int == 0:
            messages.warning(request, "Enter an amount greater than zero.")
            return HttpResponseRedirect(request.path_info)

        with transaction.atomic():
            transferred = Profile.objects.filter(
                uid=user_uid,
                balance__gte=transfer_token_amount_int,
            ).update(
                balance=F('balance') - transfer_token_amount_int,
                advertiser_balance=F('advertiser_balance') + transfer_token_amount_int,
            )

        if transferred:
            messages.success(request, f"{transfer_token_amount} tokens have been transferred to your advertiser balance.")
        else:
            messages.warning(request, "You don't have enough tokens.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/transfer.html" , context)