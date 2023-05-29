from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def rps(request):
    # sourcery skip: hoist-statement-from-if, merge-else-if-into-elif, remove-redundant-fstring

    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    last_rps_played = int(profile.last_rps_played)
    referred_by = profile.referred_by


    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)

    # Name Settings 
    rps_status_get = "rps_status"
    rps_coin_reward_get = "rps_coin_reward"
    rps_energy_cost_get = "rps_energy_cost"
    referral_commission_get = "referral_commission"
    website_total_coins_claimed_get = "website_total_coins_claimed"

    # Getting Settings 
    rps_status_setting = Setting.objects.get( setting_name = rps_status_get )
    rps_coin_setting = Setting.objects.get( setting_name = rps_coin_reward_get )
    rps_energy_cost_setting = Setting.objects.get( setting_name = rps_energy_cost_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = website_total_coins_claimed_get )

    # Converting Settings Value 
    rps_status = rps_status_setting.setting_value
    rps_coin = float(rps_coin_setting.setting_value)
    level_bonus = bonus_percent_function(rps_coin, user_level)
    rps_energy_cost = float(rps_energy_cost_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_coins_claimed = float(website_total_coins_claimed_setting.setting_value)

    context = { 
                'rps_status' : rps_status,
                'rps_coin' : rps_coin,
                'level_bonus' : level_bonus,
                'rps_energy_cost' : rps_energy_cost,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current_time')
        rps_result = request.POST.get('rps_result')
        user_uid = request.POST.get('user_uid')

        # Updating values to send to Database 
        commission_amount = bonus_percent_function(rps_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        rps_violation_checker = last_rps_played + 3
        update_last_rps_played = int(current_time)
        update_user_energy = user_energy - rps_energy_cost
        update_user_exp = user_exp + 1
        update_user_balance = user_balance + rps_coin + level_bonus
        updated_website_total_coins_claimed = website_total_coins_claimed + rps_coin
        updated_total_coins = str(updated_website_total_coins_claimed)


        if rps_violation_checker > update_last_rps_played:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            return_message = "Cheating has been detected in your activities."
            icon_type = "error"
            message_type = "Violation detected..."

        elif rps_result == "Draw":
                Profile.objects.filter( uid = user_uid ).update(  
                    last_rps_played = update_last_rps_played,
                )
                return_message = "Draw, Very close."
                icon_type = "warning"
                message_type = "Opps..."
                
                #Create the log
                create_rps_log = Rps_history( user_uid = user_uid )
                create_rps_log.save()

        elif rps_result == "Lose":
            
            if rps_energy_cost > user_energy:
                # If user don't have enough energy 
                Profile.objects.filter( uid = user_uid ).update(  
                last_rps_played = update_last_rps_played,
                )
                return_message = "Not enough energy."
                icon_type = "warning"
                message_type = "Opps..."
            
            else:
                Profile.objects.filter( uid = user_uid ).update(  
                    energy = update_user_energy,
                    exp = update_user_exp,
                    last_rps_played = update_last_rps_played,
                )
                return_message = "You lose, Better luck next time."
                icon_type = "warning"
                message_type = "Opps..."

                #Create the log
                create_rps_log = Rps_history( user_uid = user_uid )
                create_rps_log.save()
        
        else:

            if rps_energy_cost > user_energy:
                # If user don't have enough energy 
                Profile.objects.filter( uid = user_uid ).update(  
                last_rps_played = update_last_rps_played,
                )
                return_message = "Not enough energy."
                icon_type = "warning"
                message_type = "Opps..."

            else:
                # Updating User Account in Database
                Profile.objects.filter( uid = user_uid ).update(  

                    balance = update_user_balance,
                    energy = update_user_energy,
                    exp = update_user_exp,
                    last_rps_played = update_last_rps_played,

                )
                
                Setting.objects.filter( setting_name = website_total_coins_claimed_get ).update(
                setting_value = updated_total_coins
                )

                #Create the log
                create_rps_log = Rps_history( user_uid = user_uid )
                create_rps_log.save()

                if referrer_profile is not None:
                    Profile.objects.filter( uid = referrer_uid ).update(
                        referral_rewards = update_referral_rewards
                    )
                return_message = f"{rps_coin + level_bonus} coins have been added to your balance."
                message_type = "Congratulaions..."
                icon_type = "success"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})


    return render(request , "user/rps.html" , context)
