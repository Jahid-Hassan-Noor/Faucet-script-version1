from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Profile, Setting
from user_app.models import Faucet_history, Invalid_faucet_claim
from manager_app.models import Feature
from user_app.views.views_common_functions import bonus_percent_function, getting_referrer_profile_function, getting_referrer_referral_rewards_function, getting_referrer_uid_function
from home.forms import *
from datetime import date, datetime, timedelta
from django.db.models import Q


@login_required(login_url='login')
def faucet(request):
    captcha_field = CaptchaVerify()
    captcha_field2 = CaptchaVerify2()
    today = date.today()

    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    username = profile.user.username
    user_balance = profile.balance
    user_level = profile.level
    user_exp = profile.exp
    profile_lock_until = profile.profile_lock_until
    referred_by = profile.referred_by
    last_faucet_claim = profile.last_faucet_claim

    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)
    
    # Getting Settings 
    feature = Feature.objects.get( feature_name = "faucet" )
    faucet_wait_setting = Setting.objects.get( setting_name = "faucet_wait" )
    faucet_token_setting = Setting.objects.get( setting_name = "faucet_token" )
    faucet_exp_setting = Setting.objects.get( setting_name = "faucet_exp" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )
    max_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_faucet_claims_per_day" ) 
    max_invalid_faucet_claims_setting = Setting.objects.get( setting_name = "max_invalid_faucet_claims" ) 
    faucet_extra_captcha_setting = Setting.objects.get( setting_name = "faucet_extra_captcha" )
    lock_profile_faucet_setting = Setting.objects.get( setting_name = "lock_profile_faucet" )
    claims_today = len(Faucet_history.objects.filter( Q(user_uid = user_uid) & Q(faucet_claim_time__date = today) ))


    # Converting Settings Value 
    faucet_wait = int(faucet_wait_setting.setting_value)
    faucet_token = float(faucet_token_setting.setting_value)
    faucet_exp = int(faucet_exp_setting.setting_value)
    level_bonus = bonus_percent_function(faucet_token, user_level/10)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
    max_faucet_claims_per_day = int(max_faucet_claims_per_day_setting.setting_value)
    max_invalid_faucet_claims = int(max_invalid_faucet_claims_setting.setting_value)
    faucet_extra_captcha = faucet_extra_captcha_setting.setting_value
    lock_profile_faucet = int(lock_profile_faucet_setting.setting_value)
    claims_left = max_faucet_claims_per_day - claims_today
    context = { 
                'feature': feature,
                'faucet_wait': faucet_wait,
                'faucet_token' : faucet_token,
                'level_bonus' :level_bonus,
                'captcha' : captcha_field,
                'captcha2' : captcha_field2,
                'claims_left' : claims_left,
                'max_faucet_claims_per_day' : max_faucet_claims_per_day,
                'extra_captcha' : faucet_extra_captcha,
               }


    if request.method == 'POST':
        must_fill = request.POST.get('must_fill')
        captcha = CaptchaVerify(request.POST)
        captcha2 = CaptchaVerify2(request.POST)

        time_now = datetime.now()
        profile_locked = profile_lock_until - time_now
        total_seconds = profile_locked.total_seconds()

        if total_seconds > 0:
            hours = int(total_seconds / 3600)
            minutes = int((total_seconds % 3600) / 60)
            messages.warning(request, f"Your Account is locked for {hours} Hours {minutes} Minutes.")
            return HttpResponseRedirect(request.path_info)            

        invalid_claims_today = len(Invalid_faucet_claim.objects.filter( Q(username = username) & Q(claim_time__date = today) ))
        if invalid_claims_today > max_invalid_faucet_claims:

            future_time = time_now + timedelta(hours=lock_profile_faucet) 
            Profile.objects.filter( uid = user_uid ).update(  

                profile_lock_until = future_time,
            )
            messages.warning(request, f"Invalid claim. Your Account is locked for {lock_profile_faucet} Hours.")
            return HttpResponseRedirect(request.path_info)  

        if must_fill:
            create_faucet_invalid_claim_log = Invalid_faucet_claim( 
                    username = username, 
                )
            create_faucet_invalid_claim_log.save()
            messages.warning(request, "Something went wrong.")
            return HttpResponseRedirect(request.path_info)            

        if claims_left <= 0:
            messages.info(request, "Max Faucet claims reached for today.")
            return HttpResponseRedirect(request.path_info)
        
        if not captcha.is_valid():
            create_faucet_invalid_claim_log = Invalid_faucet_claim( 
                    username = username, 
                )
            create_faucet_invalid_claim_log.save()
            messages.error(request, "Captcha Failed. Try again.")
            return HttpResponseRedirect(request.path_info)

        if faucet_extra_captcha == "on":
            if not captcha2.is_valid():
                create_faucet_invalid_claim_log = Invalid_faucet_claim( 
                        username = username, 
                    )
                create_faucet_invalid_claim_log.save()
                messages.error(request, "Wrong Text. Captcha Failed. Try again.")
                return HttpResponseRedirect(request.path_info)


        # Updating values to send to Database 
        commission_amount = bonus_percent_function(faucet_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_user_balance = user_balance + faucet_token + level_bonus
        update_user_exp = user_exp + faucet_exp
        updated_total_tokens = str(website_total_tokens_claimed + faucet_token)

        last_claim = last_faucet_claim - time_now
        last_claim_seconds = last_claim.total_seconds()
        if last_claim_seconds > faucet_wait:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")

        else:
            # Updating User Account in Database
            Profile.objects.filter( uid = user_uid ).update(  
                balance = update_user_balance,
                exp = update_user_exp,
                updated_at = time_now,
                last_faucet_claim = time_now,
            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )

            #Create the log
            create_faucet_log = Faucet_history( 
                user = username, 
                user_uid = user_uid, )
            create_faucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{faucet_token + level_bonus} tokens have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/faucet.html" , context)
