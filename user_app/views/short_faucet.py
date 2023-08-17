from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Profile, Setting
from user_app.models import Short_faucet_history
from manager_app.models import Feature
from user_app.views.views_common_functions import bonus_percent_function, getting_referrer_profile_function, getting_referrer_referral_rewards_function, getting_referrer_uid_function
from home.forms import CaptchaVerify


@login_required(login_url='login')
def short_faucet(request):
    captcha_field = CaptchaVerify()
    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_balance = profile.balance
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    short_faucet_violation_checker = int(profile.short_faucet_violation_checker)
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)
    

    # Getting Settings 
    feature_short_faucet = Feature.objects.get( feature_name = "short_faucet" )
    short_faucet_wait_setting = Setting.objects.get( setting_name = "short_faucet_wait" )
    short_faucet_token_setting = Setting.objects.get( setting_name = "short_faucet_token_reward" )
    short_faucet_exp_setting = Setting.objects.get( setting_name = "short_faucet_exp_reward" )
    short_faucet_energy_cost_setting = Setting.objects.get( setting_name = "short_faucet_energy_cost" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

    # Converting Settings Value 
    short_faucet_wait = int(short_faucet_wait_setting.setting_value)
    short_faucet_token = float(short_faucet_token_setting.setting_value)
    short_faucet_exp = int(short_faucet_exp_setting.setting_value)
    level_bonus = bonus_percent_function(short_faucet_token, user_level)
    short_faucet_energy_cost = float(short_faucet_energy_cost_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
    context = { 
                'feature_short_faucet': feature_short_faucet,
                'short_faucet_wait': short_faucet_wait,
                'short_faucet_token' : short_faucet_token,
                'level_bonus' :level_bonus,
                'short_faucet_energy_cost' : short_faucet_energy_cost,
                'captcha' : captcha_field,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        captcha = CaptchaVerify(request.POST)
        
        if not captcha.is_valid():
            messages.error(request, "Captcha Failed.")
            return HttpResponseRedirect(request.path_info)


        # Updating values to send to Database 
        commission_amount = bonus_percent_function(short_faucet_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_short_faucet_claim = int(current_time)
        update_short_faucet_violation_checker = int(current_time) + short_faucet_wait
        update_user_energy = user_energy - short_faucet_energy_cost
        update_user_balance = user_balance + short_faucet_token + level_bonus
        update_user_exp = user_exp + short_faucet_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + short_faucet_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)


        if short_faucet_violation_checker > update_last_short_faucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")

        elif short_faucet_energy_cost > user_energy:
            messages.warning(request, "Not enough energy.")

        else:
            # Updating User Account in Database
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                exp = update_user_exp,
                last_short_faucet_claim = update_last_short_faucet_claim,
                short_faucet_violation_checker = update_short_faucet_violation_checker,
            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )

            #Create the log
            create_short_faucet_log = Short_faucet_history( user_uid = user_uid )
            create_short_faucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{short_faucet_token + level_bonus} tokens have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/short_faucet.html" , context)
