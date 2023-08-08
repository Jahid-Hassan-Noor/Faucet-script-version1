from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from user_app.models import Faucet_history, Wallet
from manager_app.models import Available_currency
from home.models import Setting, Profile
from manager_app.models import Feature
from user_app.views.views_common_functions import bonus_percent_function, getting_referrer_uid_function , getting_referrer_profile_function , getting_referrer_referral_rewards_function
from home.forms import CaptchaVerify
from django.db.models import Q
from datetime import date



@login_required(login_url='login')
def faucet(request):
    
    # Getting Settings 
    faucet_token_setting = Setting.objects.get( setting_name = "faucet_token_reward" )

    # Converting Settings Value 
    faucet_token = float(faucet_token_setting.setting_value)


    wallet = Wallet.objects.get(user = request.user)
    currencies = Available_currency.objects.filter(is_active = True).values("currency_code")
    currencies_dict = dict(enumerate(currencies))

    currencies = [inner_dict['currency_code'] for inner_dict in currencies_dict.values()]

    values = []
    for c in currencies:

        selected_currency = Available_currency.objects.get(currency_code = c)
        token_to_currency = selected_currency.token_to_currency
        reward_in_crypto = token_to_currency * faucet_token
        values.append(reward_in_crypto)

    dictionary = {}
    for i in range(len(currencies)):
        dictionary[currencies[i]] = values[i]


    context = {
        "reward": dictionary,
    }

    
    return render(request , "user/faucet.html" , context)







@login_required(login_url='login')
def faucet_claim(request, key):

    captcha_field = CaptchaVerify()
    # Getting data
    currency_code = key
    wallet = Wallet.objects.get(user = request.user)
    wallet_uid = wallet.uid
    currency_balance = getattr(wallet, currency_code)
    selected_currency = Available_currency.objects.get(currency_code = currency_code)
    token_to_currency = selected_currency.token_to_currency
    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    referred_by = profile.referred_by
    today = date.today()

    # Getting Referrer account access
    referrer_profile = getting_referrer_profile_function(referred_by)
    referral_rewards = getting_referrer_referral_rewards_function(referred_by)
    referrer_uid = getting_referrer_uid_function(referred_by)
    

    # Getting Settings 
    feature_faucet = Feature.objects.get( feature_name = "faucet" )
    faucet_wait_setting = Setting.objects.get( setting_name = "faucet_wait" )
    faucet_token_setting = Setting.objects.get( setting_name = "faucet_token_reward" )
    faucet_exp_setting = Setting.objects.get( setting_name = "faucet_exp_reward" )
    faucet_energy_setting = Setting.objects.get( setting_name = "faucet_energy_reward" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )
    max_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_faucet_claims_per_day" )
    claims_today = len(Faucet_history.objects.filter( Q(user_uid = user_uid) & Q(faucet_claim_time__date = today) ))

    # Converting Settings Value 
    faucet_wait = int(faucet_wait_setting.setting_value)
    faucet_token = float(faucet_token_setting.setting_value)
    reward_in_crypto = token_to_currency * faucet_token
    faucet_exp = int(faucet_exp_setting.setting_value)
    level_bonus = bonus_percent_function(reward_in_crypto, user_level)
    faucet_energy = float(faucet_energy_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
    faucet_reward_with_commission = reward_in_crypto + level_bonus
    max_faucet_claims_per_day = int(max_faucet_claims_per_day_setting.setting_value)
    claims_left = max_faucet_claims_per_day - claims_today
 
    context = { 
                'feature_faucet' : feature_faucet,
                'faucet_wait': faucet_wait,
                'faucet_reward' : reward_in_crypto,
                'level_bonus' :level_bonus,
                'faucet_energy' : faucet_energy,
                'claims_left' : claims_left,
                'max_faucet_claims_per_day' : max_faucet_claims_per_day,
                'captcha' : captcha_field,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        captcha = CaptchaVerify(request.POST)
        
        if claims_left <= 0:
            messages.warning(request, "Max faucet claims reached for today.")
            return HttpResponseRedirect(request.path_info)
        
        if not captcha.is_valid():
            messages.error(request, "Captcha Failed.")
            return HttpResponseRedirect(request.path_info)

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(faucet_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_faucet_claim = int(current_time)
        faucet_wait_from_db = int(profile.faucet_wait)
        update_faucet_wait = int(current_time) + faucet_wait
        update_user_balance = currency_balance + faucet_reward_with_commission
        update_fields = {currency_code : update_user_balance}
        update_user_energy = user_energy + faucet_energy
        update_user_exp = user_exp + faucet_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + faucet_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)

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

            Wallet.objects.filter( uid = wallet_uid ).update(  

                **update_fields

            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )

            #Create the log
            create_faucet_log = Faucet_history( user_uid = user_uid )
            create_faucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{faucet_reward_with_commission} tokens have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/faucet_claim.html" , context)