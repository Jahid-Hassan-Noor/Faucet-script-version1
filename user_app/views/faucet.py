from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def faucet(request):

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)
    
    # Name Settings 
    faucet_status_get = "faucet_status"
    faucet_wait_get = "faucet_wait"
    faucet_coin_reward_get = "faucet_coin_reward"
    faucet_energy_reward_get = "faucet_energy_reward"
    referral_commission_get = "referral_commission"
    website_total_coins_claimed_get = "website_total_coins_claimed"

    # Getting Settings 
    faucet_status_setting = Setting.objects.get( setting_name = faucet_status_get )
    faucet_wait_setting = Setting.objects.get( setting_name = faucet_wait_get )
    faucet_coin_setting = Setting.objects.get( setting_name = faucet_coin_reward_get )
    faucet_energy_setting = Setting.objects.get( setting_name = faucet_energy_reward_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = website_total_coins_claimed_get )

    # Converting Settings Value 
    faucet_status = faucet_status_setting.setting_value
    faucet_wait = int(faucet_wait_setting.setting_value)
    faucet_coin = float(faucet_coin_setting.setting_value)
    level_bonus = bonus_percent_function(faucet_coin, user_level)
    faucet_energy = float(faucet_energy_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_coins_claimed = float(website_total_coins_claimed_setting.setting_value)
    faucet_coin_with_commission = faucet_coin + level_bonus

    context = { 
                'faucet_status' : faucet_status,
                'faucet_wait': faucet_wait,
                'faucet_coin' : faucet_coin,
                'faucet_coin_with_commission' : faucet_coin_with_commission,
                'level_bonus' :level_bonus,
                'faucet_energy' : faucet_energy,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')

        commission_amount = bonus_percent_function(faucet_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_faucet_claim = int(current_time)
        faucet_wait_from_db = int(profile.faucet_wait)
        update_faucet_wait = int(current_time) + faucet_wait
        update_user_balance = user_balance + faucet_coin + level_bonus
        update_user_energy = user_energy + faucet_energy
        update_user_exp = user_exp + 1
        updated_website_total_coins_claimed = website_total_coins_claimed + faucet_coin
        updated_total_coins = str(updated_website_total_coins_claimed)


        if faucet_wait_from_db > update_last_faucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")
        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                exp = update_user_exp,
                last_faucet_claim = update_last_faucet_claim,
                faucet_wait = update_faucet_wait,

            )

            Setting.objects.filter( setting_name = website_total_coins_claimed_get ).update(
                setting_value = updated_total_coins
            )

            #Create the log
            create_faucet_log = Faucet_history( user_uid = user_uid )
            create_faucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{faucet_coin + level_bonus} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/faucet.html" , context)