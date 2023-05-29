from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def autofaucet(request):
    
    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    autofaucet_violation_checker = int(profile.autofaucet_violation_checker)
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)
    

    # Name Settings 
    autofaucet_status_get = "autofaucet_status"
    autofaucet_wait_get = "autofaucet_wait"
    autofaucet_coin_reward_get = "autofaucet_coin_reward"
    autofaucet_energy_cost_get = "autofaucet_energy_cost"
    referral_commission_get = "referral_commission"
    website_total_coins_claimed_get = "website_total_coins_claimed"

    # Getting Settings 
    autofaucet_status_setting = Setting.objects.get( setting_name = autofaucet_status_get )
    autofaucet_wait_setting = Setting.objects.get( setting_name = autofaucet_wait_get )
    autofaucet_coin_setting = Setting.objects.get( setting_name = autofaucet_coin_reward_get )
    autofaucet_energy_cost_setting = Setting.objects.get( setting_name = autofaucet_energy_cost_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = website_total_coins_claimed_get )

    # Converting Settings Value 
    autofaucet_status = autofaucet_status_setting.setting_value
    autofaucet_wait = int(autofaucet_wait_setting.setting_value)
    autofaucet_coin = float(autofaucet_coin_setting.setting_value)
    level_bonus = bonus_percent_function(autofaucet_coin, user_level)
    autofaucet_energy_cost = float(autofaucet_energy_cost_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_coins_claimed = float(website_total_coins_claimed_setting.setting_value)

    context = { 
                'autofaucet_status': autofaucet_status,
                'autofaucet_wait': autofaucet_wait,
                'autofaucet_coin' : autofaucet_coin,
                'level_bonus' :level_bonus,
                'autofaucet_energy_cost' : autofaucet_energy_cost,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')

        # Updating values to send to Database 
        commission_amount = bonus_percent_function(autofaucet_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_autofaucet_claim = int(current_time)
        update_autofaucet_violation_checker = int(current_time) + autofaucet_wait
        update_user_energy = user_energy - autofaucet_energy_cost
        update_user_balance = user_balance + autofaucet_coin + level_bonus
        update_user_exp = user_exp + 1
        updated_website_total_coins_claimed = website_total_coins_claimed + autofaucet_coin
        updated_total_coins = str(updated_website_total_coins_claimed)


        if autofaucet_violation_checker > update_last_autofaucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")

        elif autofaucet_energy_cost > user_energy:
            messages.warning(request, "Not enough energy.")

        else:
            # Updating User Account in Database
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                exp = update_user_exp,
                last_autofaucet_claim = update_last_autofaucet_claim,
                autofaucet_violation_checker = update_autofaucet_violation_checker,
            )

            Setting.objects.filter( setting_name = website_total_coins_claimed_get ).update(
                setting_value = updated_total_coins
            )

            #Create the log
            create_autofaucet_log = Autofaucet_history( user_uid = user_uid )
            create_autofaucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{autofaucet_coin + level_bonus} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/autofaucet.html" , context)
