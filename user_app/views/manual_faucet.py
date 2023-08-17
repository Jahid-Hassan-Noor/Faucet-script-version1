from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from user_app.models import Manual_faucet_history, Wallet
from manager_app.models import Available_currency
from home.models import Setting, Profile
from manager_app.models import Feature
from user_app.views.views_common_functions import bonus_percent_function, getting_referrer_uid_function , getting_referrer_profile_function , getting_referrer_referral_rewards_function
from home.forms import CaptchaVerify
from django.db.models import Q
from datetime import date



@login_required(login_url='login')
def manual_faucet(request):
    
    # Getting Settings 
    manual_faucet_token_setting = Setting.objects.get( setting_name = "manual_faucet_token_reward" )
    feature_manual_faucet = Feature.objects.get( feature_name = "manual_faucet" )

    # Converting Settings Value 
    manual_faucet_token = float(manual_faucet_token_setting.setting_value)
    currencies = Available_currency.objects.filter(is_active = True).values("currency_code")
    currencies_dict = dict(enumerate(currencies))

    currencies = [inner_dict['currency_code'] for inner_dict in currencies_dict.values()]

    values = []
    for c in currencies:

        selected_currency = Available_currency.objects.get(currency_code = c)
        token_to_currency = selected_currency.token_to_currency
        reward_in_crypto = token_to_currency * manual_faucet_token
        values.append(reward_in_crypto)

    dictionary = {}
    for i in range(len(currencies)):
        dictionary[currencies[i]] = values[i]


    context = {
        "reward": dictionary,
        'feature_manual_faucet' : feature_manual_faucet,
    }

    
    return render(request , "user/manual_faucet.html" , context)




@login_required(login_url='login')
def manual_faucet_claim(request, key):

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
    feature_manual_faucet = Feature.objects.get( feature_name = "manual_faucet" )
    manual_faucet_wait_setting = Setting.objects.get( setting_name = "manual_faucet_wait" )
    manual_faucet_token_setting = Setting.objects.get( setting_name = "manual_faucet_token_reward" )
    manual_faucet_exp_setting = Setting.objects.get( setting_name = "manual_faucet_exp_reward" )
    manual_faucet_energy_setting = Setting.objects.get( setting_name = "manual_faucet_energy_reward" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )
    max_manual_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_manual_faucet_claims_per_day" )
    claims_today = len(Manual_faucet_history.objects.filter( Q(user_uid = user_uid) & Q(manual_faucet_claim_time__date = today) ))

    # Converting Settings Value 
    manual_faucet_wait = int(manual_faucet_wait_setting.setting_value)
    manual_faucet_token = float(manual_faucet_token_setting.setting_value)
    reward_in_crypto = round((token_to_currency * manual_faucet_token), 11)
    manual_faucet_exp = int(manual_faucet_exp_setting.setting_value)
    level_bonus = round((bonus_percent_function(reward_in_crypto, user_level)), 11)
    manual_faucet_energy = float(manual_faucet_energy_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)
    website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
    manual_faucet_reward_with_commission = reward_in_crypto + level_bonus
    max_manual_faucet_claims_per_day = int(max_manual_faucet_claims_per_day_setting.setting_value)
    claims_left = max_manual_faucet_claims_per_day - claims_today
 
    context = { 
                'feature_manual_faucet' : feature_manual_faucet,
                'manual_faucet_wait': manual_faucet_wait,
                'manual_faucet_reward' : reward_in_crypto,
                'level_bonus' :level_bonus,
                'manual_faucet_energy' : manual_faucet_energy,
                'claims_left' : claims_left,
                'max_manual_faucet_claims_per_day' : max_manual_faucet_claims_per_day,
                'captcha' : captcha_field,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        captcha = CaptchaVerify(request.POST)
        
        if claims_left <= 0:
            messages.warning(request, "Max manual_faucet claims reached for today.")
            return HttpResponseRedirect(request.path_info)
        
        if not captcha.is_valid():
            messages.error(request, "Captcha Failed.")
            return HttpResponseRedirect(request.path_info)

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(manual_faucet_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_manual_faucet_claim = int(current_time)
        manual_faucet_wait_from_db = int(profile.manual_faucet_wait)
        update_manual_faucet_wait = int(current_time) + manual_faucet_wait
        update_user_balance = currency_balance + manual_faucet_reward_with_commission
        update_fields = {currency_code : update_user_balance}
        update_user_energy = user_energy + manual_faucet_energy
        update_user_exp = user_exp + manual_faucet_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + manual_faucet_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)

        if manual_faucet_wait_from_db > update_last_manual_faucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")
        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                energy = update_user_energy,
                exp = update_user_exp,
                last_manual_faucet_claim = update_last_manual_faucet_claim,
                manual_faucet_wait = update_manual_faucet_wait,

            )

            Wallet.objects.filter( uid = wallet_uid ).update(  

                **update_fields

            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )

            #Create the log
            create_manual_faucet_log = Manual_faucet_history( user_uid = user_uid )
            create_manual_faucet_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{manual_faucet_reward_with_commission} tokens have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/manual_faucet_claim.html" , context)