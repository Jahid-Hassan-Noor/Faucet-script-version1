from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from home.models import Setting
from django.contrib.sites.models import Site
from manager_app.models import Feature


@staff_member_required(login_url='error500')
def manager_settings(request):

            # Getting Settings 
    # Website Settings 
    instant_withdraw = Feature.objects.get( feature_name = "instant_withdraw" )
    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )
    instant_ptc_approval_setting = Setting.objects.get( setting_name = "instant_ptc_approval" )
    offerwall_points_to_tokens_setting = Setting.objects.get( setting_name = "offerwall_points_to_tokens" )
    offerwall_points_instant_payment_setting = Setting.objects.get( setting_name = "offerwall_points_instant_payment" )
    minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )
    instant_withdraw_limit_setting = Setting.objects.get( setting_name = "instant_withdraw_limit" )
    minimum_deposit_setting = Setting.objects.get( setting_name = "minimum_deposit" )
    max_withdraws_per_day_setting = Setting.objects.get( setting_name = "max_withdraws_per_day" )
    referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )

    # Website Details 
    website_name_setting = Setting.objects.get( setting_name = "website_name" )
    website_description_setting = Setting.objects.get( setting_name = "website_description" )
    website_domain_setting = Site.objects.get( id = 2 )

    # APIs
    faucetpay_api_setting = Setting.objects.get( setting_name = "faucetpay_api" )
    faucetpay_merchant_username_setting = Setting.objects.get( setting_name = "faucetpay_merchant_username" )
    proxycheck_api_setting = Setting.objects.get( setting_name = "proxycheck_api" )
    ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
    ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )


                # Settings Value 
    # Website Settings 
    instant_ptc_approval = instant_ptc_approval_setting.setting_value
    token_to_dollar = token_to_dollar_setting.setting_value
    token_to_dollar = "{:.8f}".format(float(token_to_dollar))
    offerwall_points_to_tokens = offerwall_points_to_tokens_setting.setting_value
    offerwall_points_instant_payment = offerwall_points_instant_payment_setting.setting_value
    minimum_withdraw_amount = minimum_withdraw_amount_setting.setting_value
    instant_withdraw_limit = instant_withdraw_limit_setting.setting_value
    minimum_deposit = minimum_deposit_setting.setting_value
    max_withdraws_per_day = max_withdraws_per_day_setting.setting_value
    referral_commission = referral_commission_setting.setting_value

    # Website Details 
    website_name = website_name_setting.setting_value
    website_description = website_description_setting.setting_value
    website_domain = website_domain_setting.domain

    # APIs
    faucetpay_api = faucetpay_api_setting.setting_value
    faucetpay_merchant_username = faucetpay_merchant_username_setting.setting_value
    proxycheck_api = proxycheck_api_setting.setting_value
    ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
    ccpayment_app_id = ccpayment_app_id_setting.setting_value

    context = {
        # Website Settings 
        "instant_withdraw": instant_withdraw,
        'instant_ptc_approval' : instant_ptc_approval,
        'token_to_dollar' : token_to_dollar,
        'offerwall_points_to_tokens' : offerwall_points_to_tokens,
        'offerwall_points_instant_payment' : offerwall_points_instant_payment,
        'minimum_withdraw_amount' : minimum_withdraw_amount,
        'instant_withdraw_limit' : instant_withdraw_limit,
        'minimum_deposit' : minimum_deposit,
        'max_withdraws_per_day' : max_withdraws_per_day,
        'referral_commission' : referral_commission,

        # Website Details 
        'website_name' : website_name,
        'website_description' : website_description,
        'website_domain' : website_domain,

        # APIs 
        'faucetpay_api' : faucetpay_api,
        'faucetpay_merchant_username' : faucetpay_merchant_username,
        'proxycheck_api' : proxycheck_api,
        'ccpayment_app_secret' : ccpayment_app_secret,
        'ccpayment_app_id' : ccpayment_app_id,
        }
    
    return render(request , "manager/settings.html", context)


# Update Website General Settings

@staff_member_required(login_url='error500')
def manager_update_website_settings(request):
    if request.method == 'POST':
        instant_withdraw_checkbox = request.POST.get('instant_withdraw_checkbox')
        instant_ptc_approval_checkbox = request.POST.get('instant_ptc_approval_checkbox')
        anti_adblocker_checkbox = request.POST.get('anti_adblocker_checkbox')
        website_status_checkbox = request.POST.get('website_status_checkbox')
        token_to_dollar = request.POST.get('token_to_dollar')
        offerwall_points_to_tokens = request.POST.get('offerwall_points_to_tokens')
        offerwall_points_instant_payment = request.POST.get('offerwall_points_instant_payment')
        minimum_withdraw_amount = request.POST.get('minimum_withdraw_amount')
        instant_withdraw_limit = request.POST.get('instant_withdraw_limit')
        minimum_deposit = request.POST.get('minimum_deposit')
        max_withdraws_per_day = request.POST.get('max_withdraws_per_day')
        referral_commission = request.POST.get('referral_commission')

        checkbox_value = instant_withdraw_checkbox == "on"

        try:
            token_to_dollar = float(token_to_dollar)
            offerwall_points_to_tokens = float(offerwall_points_to_tokens)
            offerwall_points_instant_payment = float(offerwall_points_instant_payment)
            minimum_withdraw_amount = float(minimum_withdraw_amount)
            instant_withdraw_limit = int(instant_withdraw_limit)
            minimum_deposit = int(minimum_deposit)
            max_withdraws_per_day = int(max_withdraws_per_day)
            referral_commission = float(referral_commission)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_settings")
        

        Feature.objects.filter( feature_name = "instant_withdraw" ).update(  
                    is_on = checkbox_value,
                )

        Setting.objects.filter( setting_name = "instant_ptc_approval" ).update(  
                    setting_value = instant_ptc_approval_checkbox,
                )
        Setting.objects.filter( setting_name = "anti_adblocker" ).update(  
                    setting_value = anti_adblocker_checkbox,
                )
        Setting.objects.filter( setting_name = "website_status" ).update(  
                    setting_value = website_status_checkbox,
                )
        Setting.objects.filter( setting_name = "token_to_dollar" ).update(  
                    setting_value = token_to_dollar,
                )
        Setting.objects.filter( setting_name = "offerwall_points_to_tokens" ).update(  
                    setting_value = offerwall_points_to_tokens,
                )
        Setting.objects.filter( setting_name = "offerwall_points_instant_payment" ).update(  
                    setting_value = offerwall_points_instant_payment,
                )
        Setting.objects.filter( setting_name = "minimum_withdraw_amount" ).update(  
                    setting_value = minimum_withdraw_amount,
                )
        Setting.objects.filter( setting_name = "instant_withdraw_limit" ).update(  
                    setting_value = instant_withdraw_limit,
                )
        Setting.objects.filter( setting_name = "minimum_deposit" ).update(  
                    setting_value = minimum_deposit,
                )
        Setting.objects.filter( setting_name = "max_withdraws_per_day" ).update(  
                    setting_value = max_withdraws_per_day,
                )
        Setting.objects.filter( setting_name = "referral_commission" ).update(  
                    setting_value = referral_commission,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")




# Update Website Details 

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
        Site.objects.filter( id = 2 ).update(  
                    domain = website_domain,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_settings")
    
    return redirect("manager_settings")




# Update API Settings 

@staff_member_required(login_url='error500')
def manager_update_apis(request):
    if request.method == 'POST':
        faucetpay_api = request.POST.get('faucetpay_api')
        faucetpay_merchant_username = request.POST.get('faucetpay_merchant_username')
        proxycheck_api = request.POST.get('proxycheck_api')
        ccpayment_app_secret = request.POST.get('ccpayment_app_secret')
        ccpayment_app_id = request.POST.get('ccpayment_app_id')

        Setting.objects.filter( setting_name = "faucetpay_api" ).update(  
                    setting_value = faucetpay_api,
                )
        Setting.objects.filter( setting_name = "faucetpay_merchant_username" ).update(  
                    setting_value = faucetpay_merchant_username,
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
