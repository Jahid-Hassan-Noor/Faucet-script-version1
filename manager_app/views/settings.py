from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from home.models import Setting
from django.contrib.sites.models import Site
from manager_app.models import Feature


@staff_member_required(login_url='error500')
def manager_settings(request):

                    # Getting Settings 
    # Coin Reward 
    manual_faucet_token_setting = Setting.objects.get( setting_name = "manual_faucet_token_reward" )
    short_faucet_token_setting = Setting.objects.get( setting_name = "short_faucet_token_reward" )
    rps_token_setting = Setting.objects.get( setting_name = "rps_token_reward" )

    # Energy 
    manual_faucet_energy_setting = Setting.objects.get( setting_name = "manual_faucet_energy_reward" )
    auto_faucet_energy_setting = Setting.objects.get( setting_name = "auto_faucet_energy_reward" )
    short_faucet_energy_setting = Setting.objects.get( setting_name = "short_faucet_energy_cost" )
    rps_energy_setting = Setting.objects.get( setting_name = "rps_energy_cost" )

    # Timer 
    manual_faucet_wait_setting = Setting.objects.get( setting_name = "manual_faucet_wait" )
    short_faucet_wait_setting = Setting.objects.get( setting_name = "short_faucet_wait" )
    shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )

    # EXP Reward 
    manual_faucet_exp_setting = Setting.objects.get( setting_name = "manual_faucet_exp_reward" )
    auto_faucet_exp_setting = Setting.objects.get( setting_name = "auto_faucet_exp_reward" )
    short_faucet_exp_setting = Setting.objects.get( setting_name = "short_faucet_exp_reward" )
    rps_exp_setting = Setting.objects.get( setting_name = "rps_exp_reward" )
    ptc_exp_setting = Setting.objects.get( setting_name = "ptc_exp_reward" )
    shortlinks_exp_setting = Setting.objects.get( setting_name = "shortlinks_exp_reward" )
    offerwall_exp_setting = Setting.objects.get( setting_name = "offerwall_exp_reward" )

    # Website Settings 
    instant_withdraw = Feature.objects.get( feature_name = "instant_withdraw" )
    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )
    minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )
    max_withdraws_per_day_setting = Setting.objects.get( setting_name = "max_withdraws_per_day" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    max_manual_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_manual_faucet_claims_per_day" )
    coin_swap_commission_setting = Setting.objects.get( setting_name = "coin_swap_commission" )

    # Website Details 
    website_name_setting = Setting.objects.get( setting_name = "website_name" )
    website_description_setting = Setting.objects.get( setting_name = "website_description" )
    website_domain_setting = Site.objects.get( id = 1 )

    # APIs
    faucetpay_api_setting = Setting.objects.get( setting_name = "faucetpay_api" )
    proxycheck_api_setting = Setting.objects.get( setting_name = "proxycheck_api" )
    ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
    ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )

                
                # Settings Value 
    # Coin Reward
    rps_token = rps_token_setting.setting_value
    manual_faucet_token = manual_faucet_token_setting.setting_value
    short_faucet_token = short_faucet_token_setting.setting_value

    # Energy 
    manual_faucet_energy = manual_faucet_energy_setting.setting_value
    auto_faucet_energy = auto_faucet_energy_setting.setting_value
    short_faucet_energy = short_faucet_energy_setting.setting_value
    rps_energy = rps_energy_setting.setting_value

    # Timer 
    manual_faucet_wait = manual_faucet_wait_setting.setting_value
    short_faucet_wait = short_faucet_wait_setting.setting_value
    shortlink_timeout = shortlink_timeout_setting.setting_value

    # EXP Reward
    manual_faucet_exp = manual_faucet_exp_setting.setting_value
    auto_faucet_exp = auto_faucet_exp_setting.setting_value
    short_faucet_exp = short_faucet_exp_setting.setting_value
    rps_exp = rps_exp_setting.setting_value
    ptc_exp = ptc_exp_setting.setting_value
    shortlinks_exp = shortlinks_exp_setting.setting_value
    offerwall_exp = offerwall_exp_setting.setting_value

    # Website Settings 
    token_to_dollar = token_to_dollar_setting.setting_value
    token_to_dollar = "{:.8f}".format(float(token_to_dollar))
    minimum_withdraw_amount = minimum_withdraw_amount_setting.setting_value
    max_withdraws_per_day = max_withdraws_per_day_setting.setting_value
    referral_commission = referral_commission_setting.setting_value
    max_manual_faucet_claims_per_day = max_manual_faucet_claims_per_day_setting.setting_value
    coin_swap_commission = coin_swap_commission_setting.setting_value

    # Website Details 
    website_name = website_name_setting.setting_value
    website_description = website_description_setting.setting_value
    website_domain = website_domain_setting.domain

    # APIs
    faucetpay_api = faucetpay_api_setting.setting_value
    proxycheck_api = proxycheck_api_setting.setting_value
    ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
    ccpayment_app_id = ccpayment_app_id_setting.setting_value

    context = {
            # Coin Rewards 
            'manual_faucet_token' : manual_faucet_token,
            'short_faucet_token' : short_faucet_token,
            'rps_token' : rps_token,

            # Energy
            'manual_faucet_energy' : manual_faucet_energy,
            'auto_faucet_energy' : auto_faucet_energy,
            'short_faucet_energy' : short_faucet_energy,
            'rps_energy' : rps_energy,

            # Timer 
            'manual_faucet_wait': manual_faucet_wait,
            'short_faucet_wait': short_faucet_wait,
            'shortlink_timeout': shortlink_timeout,

            # EXP Rewards 
            'manual_faucet_exp' : manual_faucet_exp,
            'auto_faucet_exp' : auto_faucet_exp,
            'short_faucet_exp' : short_faucet_exp,
            'rps_exp' : rps_exp,
            'ptc_exp' : ptc_exp,
            'shortlinks_exp' : shortlinks_exp,
            'offerwall_exp' : offerwall_exp,

            # Website Settings 
            "instant_withdraw": instant_withdraw,
            'token_to_dollar' : token_to_dollar,
            'minimum_withdraw_amount' : minimum_withdraw_amount,
            'max_withdraws_per_day' : max_withdraws_per_day,
            'referral_commission' : referral_commission,
            'max_manual_faucet_claims_per_day' : max_manual_faucet_claims_per_day,
            'coin_swap_commission' : coin_swap_commission,

            # Website Details 
            'website_name' : website_name,
            'website_description' : website_description,
            'website_domain' : website_domain,

            # APIs 
            'faucetpay_api' : faucetpay_api,
            'proxycheck_api' : proxycheck_api,
            'ccpayment_app_secret' : ccpayment_app_secret,
            'ccpayment_app_id' : ccpayment_app_id,
    }
    
    return render(request , "manager/settings.html", context)



@staff_member_required(login_url='error500')
def manager_update_rewards(request):
    if request.method == 'POST':
        manual_faucet_token = request.POST.get('manual_faucet_token')
        short_faucet_token = request.POST.get('short_faucet_token')
        rps_token = request.POST.get('rps_token')

        try:
            manual_faucet_token = float(manual_faucet_token)
            short_faucet_token = float(short_faucet_token)
            rps_token = float(rps_token)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "manual_faucet_token_reward" ).update(  
                    setting_value = manual_faucet_token,
                )
        Setting.objects.filter( setting_name = "short_faucet_token_reward" ).update(  
                    setting_value = short_faucet_token,
                )
        Setting.objects.filter( setting_name = "rps_token_reward" ).update(  
                    setting_value = rps_token,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")

    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_energy(request):
    if request.method == 'POST':
        manual_faucet_energy = request.POST.get('manual_faucet_energy')
        auto_faucet_energy = request.POST.get('auto_faucet_energy')
        short_faucet_energy = request.POST.get('short_faucet_energy')
        rps_energy = request.POST.get('rps_energy')

        try:
            manual_faucet_energy = float(manual_faucet_energy)
            auto_faucet_energy = float(auto_faucet_energy)
            short_faucet_energy = float(short_faucet_energy)
            rps_energy = float(rps_energy)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "manual_faucet_energy_reward" ).update(  
                    setting_value = manual_faucet_energy,
                )
        Setting.objects.filter( setting_name = "auto_faucet_energy_reward" ).update(  
                    setting_value = manual_faucet_energy,
                )
        Setting.objects.filter( setting_name = "short_faucet_energy_cost" ).update(  
                    setting_value = short_faucet_energy,
                )
        Setting.objects.filter( setting_name = "rps_energy_cost" ).update(  
                    setting_value = rps_energy,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_timers(request):
    if request.method == 'POST':
        manual_faucet_wait = request.POST.get('manual_faucet_wait')
        short_faucet_wait = request.POST.get('short_faucet_wait')
        shortlink_timeout = request.POST.get('shortlink_timeout')

        try:
            manual_faucet_wait = int(manual_faucet_wait)
            short_faucet_wait = int(short_faucet_wait)
            shortlink_timeout = int(shortlink_timeout)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "manual_faucet_wait" ).update(  
                    setting_value = manual_faucet_wait,
                )
        Setting.objects.filter( setting_name = "short_faucet_wait" ).update(  
                    setting_value = short_faucet_wait,
                )
        Setting.objects.filter( setting_name = "shortlink_timeout" ).update(  
                    setting_value = shortlink_timeout,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_exps(request):
    if request.method == 'POST':
        manual_faucet_exp = request.POST.get('manual_faucet_exp')
        auto_faucet_exp = request.POST.get('auto_faucet_exp')
        short_faucet_exp = request.POST.get('short_faucet_exp')
        rps_exp = request.POST.get('rps_exp')
        ptc_exp = request.POST.get('ptc_exp')
        shortlinks_exp = request.POST.get('shortlinks_exp')
        offerwall_exp = request.POST.get('offerwall_exp')

        try:
            manual_faucet_exp = int(manual_faucet_exp)
            auto_faucet_exp = int(auto_faucet_exp)
            short_faucet_exp = int(short_faucet_exp)
            rps_exp = int(rps_exp)
            ptc_exp = int(ptc_exp)
            shortlinks_exp = int(shortlinks_exp)
            offerwall_exp = int(offerwall_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "manual_faucet_exp_reward" ).update(  
                    setting_value = manual_faucet_exp,
                )
        Setting.objects.filter( setting_name = "auto_faucet_exp_reward" ).update(  
                    setting_value = manual_faucet_exp,
                )
        Setting.objects.filter( setting_name = "short_faucet_exp_reward" ).update(  
                    setting_value = short_faucet_exp,
                )
        Setting.objects.filter( setting_name = "rps_exp_reward" ).update(  
                    setting_value = rps_exp,
                )
        Setting.objects.filter( setting_name = "ptc_exp_reward" ).update(  
                    setting_value = ptc_exp,
                )
        Setting.objects.filter( setting_name = "shortlinks_exp_reward" ).update(  
                    setting_value = shortlinks_exp,
                )
        Setting.objects.filter( setting_name = "offerwall_exp_reward" ).update(  
                    setting_value = offerwall_exp,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_website_settings(request):
    if request.method == 'POST':
        instant_withdraw_checkbox = request.POST.get('instant_withdraw_checkbox')
        token_to_dollar = request.POST.get('token_to_dollar')
        minimum_withdraw_amount = request.POST.get('minimum_withdraw_amount')
        max_withdraws_per_day = request.POST.get('max_withdraws_per_day')
        referral_commission = request.POST.get('referral_commission')
        max_manual_faucet_claims_per_day = request.POST.get('max_manual_faucet_claims_per_day')
        coin_swap_commission = request.POST.get('coin_swap_commission')

        checkbox_value = instant_withdraw_checkbox == "on"

        try:
            token_to_dollar = float(token_to_dollar)
            minimum_withdraw_amount = float(minimum_withdraw_amount)
            max_withdraws_per_day = int(max_withdraws_per_day)
            referral_commission = float(referral_commission)
            max_manual_faucet_claims_per_day = int(max_manual_faucet_claims_per_day)
            coin_swap_commission = int(coin_swap_commission)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Feature.objects.filter( feature_name = "instant_withdraw" ).update(  
                    is_on = checkbox_value,
                )

        Setting.objects.filter( setting_name = "token_to_dollar" ).update(  
                    setting_value = token_to_dollar,
                )
        Setting.objects.filter( setting_name = "minimum_withdraw_amount" ).update(  
                    setting_value = minimum_withdraw_amount,
                )
        Setting.objects.filter( setting_name = "max_withdraws_per_day" ).update(  
                    setting_value = max_withdraws_per_day,
                )
        Setting.objects.filter( setting_name = "referral_commission" ).update(  
                    setting_value = referral_commission,
                )
        Setting.objects.filter( setting_name = "max_manual_faucet_claims_per_day" ).update(  
                    setting_value = max_manual_faucet_claims_per_day,
                )
        Setting.objects.filter( setting_name = "coin_swap_commission" ).update(  
                    setting_value = coin_swap_commission,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_website_details(request):
    if request.method == 'POST':
        website_name = request.POST.get('website_name')
        website_description = request.POST.get('website_description')
        website_domain = request.POST.get('website_domain')

        Setting.objects.filter( setting_name = "website_name" ).update(  
                    setting_value = website_name,
                )
        Setting.objects.filter( setting_name = "website_description" ).update(  
                    setting_value = website_description,
                )
        Site.objects.filter( id = 1 ).update(  
                    domain = website_domain,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")



@staff_member_required(login_url='error500')
def manager_update_apis(request):
    if request.method == 'POST':
        faucetpay_api = request.POST.get('faucetpay_api')
        proxycheck_api = request.POST.get('proxycheck_api')
        ccpayment_app_secret = request.POST.get('ccpayment_app_secret')
        ccpayment_app_id = request.POST.get('ccpayment_app_id')

        Setting.objects.filter( setting_name = "faucetpay_api" ).update(  
                    setting_value = faucetpay_api,
                )
        Setting.objects.filter( setting_name = "proxycheck_api" ).update(  
                    setting_value = proxycheck_api,
                )
        Setting.objects.filter( setting_name = "ccpayment_app_secret" ).update(  
                    setting_value = ccpayment_app_secret,
                )
        Setting.objects.filter( setting_name = "ccpayment_app_id" ).update(  
                    setting_value = ccpayment_app_id,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")
