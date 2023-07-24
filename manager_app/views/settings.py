from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from home.models import *
from user_app.models import *
# from user_app.views.views_common_functions import *


@staff_member_required(login_url='error500')
def manager_settings(request):

                    # Getting Settings 
    # Coin Reward 
    faucet_token_setting = Setting.objects.get( setting_name = "faucet_token_reward" )
    autofaucet_token_setting = Setting.objects.get( setting_name = "autofaucet_token_reward" )
    rps_token_setting = Setting.objects.get( setting_name = "rps_token_reward" )

    # Energy 
    faucet_energy_setting = Setting.objects.get( setting_name = "faucet_energy_reward" )
    autofaucet_energy_setting = Setting.objects.get( setting_name = "autofaucet_energy_cost" )
    rps_energy_setting = Setting.objects.get( setting_name = "rps_energy_cost" )

    # Timer 
    faucet_wait_setting = Setting.objects.get( setting_name = "faucet_wait" )
    autofaucet_wait_setting = Setting.objects.get( setting_name = "autofaucet_wait" )
    shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )

    # EXP Reward 
    faucet_exp_setting = Setting.objects.get( setting_name = "faucet_exp_reward" )
    autofaucet_exp_setting = Setting.objects.get( setting_name = "autofaucet_exp_reward" )
    rps_exp_setting = Setting.objects.get( setting_name = "rps_exp_reward" )
    ptc_exp_setting = Setting.objects.get( setting_name = "ptc_exp_reward" )
    shortlinks_exp_setting = Setting.objects.get( setting_name = "shortlinks_exp_reward" )
    offerwall_exp_setting = Setting.objects.get( setting_name = "offerwall_exp_reward" )

    # Website Settings 
    instant_withdraw = Feature.objects.get( feature_name = "instant withdraw" )
    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )
    minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )
    max_withdraws_per_day_setting = Setting.objects.get( setting_name = "max_withdraws_per_day" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
    max_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_faucet_claims_per_day" )

    # Website Details 
    website_name_setting = Setting.objects.get( setting_name = "website_name" )
    website_description_setting = Setting.objects.get( setting_name = "website_description" )
    website_domain_setting = Site.objects.get( id = 1 )

    # APIs
    faucetpay_api_setting = Setting.objects.get( setting_name = "faucetpay_api" )
    proxycheck_api_setting = Setting.objects.get( setting_name = "proxycheck_api" )

                
                # Settings Value 
    # Coin Reward
    rps_token = rps_token_setting.setting_value
    faucet_token = faucet_token_setting.setting_value
    autofaucet_token = autofaucet_token_setting.setting_value

    # Energy 
    faucet_energy = faucet_energy_setting.setting_value
    autofaucet_energy = autofaucet_energy_setting.setting_value
    rps_energy = rps_energy_setting.setting_value

    # Timer 
    faucet_wait = faucet_wait_setting.setting_value
    autofaucet_wait = autofaucet_wait_setting.setting_value
    shortlink_timeout = shortlink_timeout_setting.setting_value

    # EXP Reward
    faucet_exp = faucet_exp_setting.setting_value
    autofaucet_exp = autofaucet_exp_setting.setting_value
    rps_exp = rps_exp_setting.setting_value
    ptc_exp = ptc_exp_setting.setting_value
    shortlinks_exp = shortlinks_exp_setting.setting_value
    offerwall_exp = offerwall_exp_setting.setting_value

    # Website Settings 
    token_to_dollar = token_to_dollar_setting.setting_value
    minimum_withdraw_amount = minimum_withdraw_amount_setting.setting_value
    max_withdraws_per_day = max_withdraws_per_day_setting.setting_value
    referral_commission = referral_commission_setting.setting_value
    max_faucet_claims_per_day = max_faucet_claims_per_day_setting.setting_value

    # Website Details 
    website_name = website_name_setting.setting_value
    website_description = website_description_setting.setting_value
    website_domain = website_domain_setting.domain

    # APIs
    faucetpay_api = faucetpay_api_setting.setting_value
    proxycheck_api = proxycheck_api_setting.setting_value

    context = {
            # Coin Rewards 
            'faucet_token' : faucet_token,
            'autofaucet_token' : autofaucet_token,
            'rps_token' : rps_token,

            # Energy
            'faucet_energy' : faucet_energy,
            'autofaucet_energy' : autofaucet_energy,
            'rps_energy' : rps_energy,

            # Timer 
            'faucet_wait': faucet_wait,
            'autofaucet_wait': autofaucet_wait,
            'shortlink_timeout': shortlink_timeout,

            # EXP Rewards 
            'faucet_exp' : faucet_exp,
            'autofaucet_exp' : autofaucet_exp,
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
            'max_faucet_claims_per_day' : max_faucet_claims_per_day,

            # Website Details 
            'website_name' : website_name,
            'website_description' : website_description,
            'website_domain' : website_domain,

            # APIs 
            'faucetpay_api' : faucetpay_api,
            'proxycheck_api' : proxycheck_api,
    }
    
    return render(request , "manager/settings.html", context)



@staff_member_required(login_url='error500')
def manager_update_rewards(request):
    if request.method == 'POST':
        faucet_token = request.POST.get('faucet_token')
        autofaucet_token = request.POST.get('autofaucet_token')
        rps_token = request.POST.get('rps_token')

        try:
            faucet_token = float(faucet_token)
            autofaucet_token = float(autofaucet_token)
            rps_token = float(rps_token)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "faucet_token_reward" ).update(  
                    setting_value = faucet_token,
                )
        Setting.objects.filter( setting_name = "autofaucet_token_reward" ).update(  
                    setting_value = autofaucet_token,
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
        faucet_energy = request.POST.get('faucet_energy')
        autofaucet_energy = request.POST.get('autofaucet_energy')
        rps_energy = request.POST.get('rps_energy')

        try:
            faucet_energy = float(faucet_energy)
            autofaucet_energy = float(autofaucet_energy)
            rps_energy = float(rps_energy)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "faucet_energy_reward" ).update(  
                    setting_value = faucet_energy,
                )
        Setting.objects.filter( setting_name = "autofaucet_energy_cost" ).update(  
                    setting_value = autofaucet_energy,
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
        faucet_wait = request.POST.get('faucet_wait')
        autofaucet_wait = request.POST.get('autofaucet_wait')
        shortlink_timeout = request.POST.get('shortlink_timeout')

        try:
            faucet_wait = int(faucet_wait)
            autofaucet_wait = int(autofaucet_wait)
            shortlink_timeout = int(shortlink_timeout)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "faucet_wait" ).update(  
                    setting_value = faucet_wait,
                )
        Setting.objects.filter( setting_name = "autofaucet_wait" ).update(  
                    setting_value = autofaucet_wait,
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
        faucet_exp = request.POST.get('faucet_exp')
        autofaucet_exp = request.POST.get('autofaucet_exp')
        rps_exp = request.POST.get('rps_exp')
        ptc_exp = request.POST.get('ptc_exp')
        shortlinks_exp = request.POST.get('shortlinks_exp')
        offerwall_exp = request.POST.get('offerwall_exp')

        try:
            faucet_exp = int(faucet_exp)
            autofaucet_exp = int(autofaucet_exp)
            rps_exp = int(rps_exp)
            ptc_exp = int(ptc_exp)
            shortlinks_exp = int(shortlinks_exp)
            offerwall_exp = int(offerwall_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Setting.objects.filter( setting_name = "faucet_exp_reward" ).update(  
                    setting_value = faucet_exp,
                )
        Setting.objects.filter( setting_name = "autofaucet_exp_reward" ).update(  
                    setting_value = autofaucet_exp,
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
        max_faucet_claims_per_day = request.POST.get('max_faucet_claims_per_day')

        checkbox_value = instant_withdraw_checkbox == "on"

        try:
            token_to_dollar = float(token_to_dollar)
            minimum_withdraw_amount = float(minimum_withdraw_amount)
            max_withdraws_per_day = int(max_withdraws_per_day)
            referral_commission = float(referral_commission)
            max_faucet_claims_per_day = int(max_faucet_claims_per_day)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Feature.objects.filter( feature_name = "instant withdraw" ).update(  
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
        Setting.objects.filter( setting_name = "max_faucet_claims_per_day" ).update(  
                    setting_value = max_faucet_claims_per_day,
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

        Setting.objects.filter( setting_name = "faucetpay_api" ).update(  
                    setting_value = faucetpay_api,
                )
        Setting.objects.filter( setting_name = "proxycheck_api" ).update(  
                    setting_value = proxycheck_api,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")
