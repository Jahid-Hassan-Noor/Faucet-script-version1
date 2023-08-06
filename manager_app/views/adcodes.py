from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from home.models import Ads_code


@staff_member_required(login_url='error500')
def manager_adcodes(request):

                    # Getting Ads_codes
    # Home Template 
    home_before_stats_ad_setting = Ads_code.objects.get( code_tag = "home_before_stats" )
    home_before_payment_proofs_ad_setting = Ads_code.objects.get( code_tag = "home_before_payment_proofs" )

    # Base Template 
    website_top_ad_setting = Ads_code.objects.get( code_tag = "website_top" )
    website_footer_ad_setting = Ads_code.objects.get( code_tag = "website_footer" )

    # Dashboard template
    dashboard_after_stats_ad_setting = Ads_code.objects.get( code_tag = "dashboard_after_stats" )
    dashboard_before_referrals_ad_setting = Ads_code.objects.get( code_tag = "dashboard_before_referrals" )

    # Withdraw page 2 template
    withdraw_top_ad_setting = Ads_code.objects.get( code_tag = "withdraw_top" )
    withdraw_before_captcha_ad_setting = Ads_code.objects.get( code_tag = "withdraw_before_captcha" )

    # Profile template
    profile_left_ad_setting = Ads_code.objects.get( code_tag = "profile_left" )
    profile_right_ad_setting = Ads_code.objects.get( code_tag = "profile_right" )

    # Settings template
    settings_left_ad_setting = Ads_code.objects.get( code_tag = "settings_left" )
    settings_right_ad_setting = Ads_code.objects.get( code_tag = "settings_right" )
    settings_before_pass_reset_ad_setting = Ads_code.objects.get( code_tag = "settings_before_pass_reset" )

    # Notifications template
    notifications_top_ad_setting = Ads_code.objects.get( code_tag = "notifications_top" )
    notifications_before_pagination_ad_setting = Ads_code.objects.get( code_tag = "notifications_before_pagination" )

    # Deposit template
    deposit_left_ad_setting = Ads_code.objects.get( code_tag = "deposit_left" )
    deposit_right_ad_setting = Ads_code.objects.get( code_tag = "deposit_right" )

    # Create-Ads template
    create_ads_before_create_new_ad_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
    # settings_right_ad_setting = Ads_code.objects.get( code_tag = "settings_right" )

    # Login Register template
    login_before_captcha_ad_setting = Ads_code.objects.get( code_tag = "login_before_captcha" )
    register_before_captcha_ad_setting = Ads_code.objects.get( code_tag = "register_before_captcha" )

                
                # Ads-Codes 
    # Home Template 
    home_before_stats_ad = home_before_stats_ad_setting.ads_code
    home_before_payment_proofs_ad = home_before_payment_proofs_ad_setting.ads_code

    # Base Template 
    website_top_ad = website_top_ad_setting.ads_code
    website_footer_ad = website_footer_ad_setting.ads_code

    # Dashboard Template 
    dashboard_after_stats_ad = dashboard_after_stats_ad_setting.ads_code
    dashboard_before_referrals_ad = dashboard_before_referrals_ad_setting.ads_code

    # Withdraw page 2 Template 
    withdraw_top_ad = withdraw_top_ad_setting.ads_code
    withdraw_before_captcha_ad = withdraw_before_captcha_ad_setting.ads_code

    # Profile Template 
    profile_left_ad = profile_left_ad_setting.ads_code
    profile_right_ad = profile_right_ad_setting.ads_code

    # Settings Template 
    settings_left_ad = settings_left_ad_setting.ads_code
    settings_right_ad = settings_right_ad_setting.ads_code
    settings_before_pass_reset_ad = settings_before_pass_reset_ad_setting.ads_code

    # Notifications Template 
    notifications_top_ad = notifications_top_ad_setting.ads_code
    notifications_before_pagination_ad = notifications_before_pagination_ad_setting.ads_code
    
    # Deposit Template 
    deposit_left_ad = deposit_left_ad_setting.ads_code
    deposit_right_ad = deposit_right_ad_setting.ads_code

    # Create-Ads Template 
    create_ads_before_create_new_ad = create_ads_before_create_new_ad_setting.ads_code
    # settings_right_ad = settings_right_ad_setting.ads_code

    # Login Register Template 
    login_before_captcha_ad = login_before_captcha_ad_setting.ads_code
    register_before_captcha_ad = register_before_captcha_ad_setting.ads_code



    context = {
        # Home Template 
        'home_before_stats': home_before_stats_ad,
        'home_before_payment_proofs': home_before_payment_proofs_ad,

        # Base Template 
        'website_top': website_top_ad,
        'website_footer': website_footer_ad,

        # Dashboard Template 
        'dashboard_after_stats': dashboard_after_stats_ad,
        'dashboard_before_referrals': dashboard_before_referrals_ad,

        # Withdraw page 2 Template 
        'withdraw_top': withdraw_top_ad,
        'withdraw_before_captcha': withdraw_before_captcha_ad,

        # Profile Template 
        'profile_left': profile_left_ad,
        'profile_right': profile_right_ad,

        # Settings Template 
        'settings_left': settings_left_ad,
        'settings_right': settings_right_ad,
        'settings_before_pass_reset': settings_before_pass_reset_ad,

        # Notifications Template 
        'notifications_top': notifications_top_ad,
        'notifications_before_pagination': notifications_before_pagination_ad,

        # Deposit Template 
        'deposit_left': deposit_left_ad,
        'deposit_right': deposit_right_ad,

        # Create-Ads Template 
        'create_ads_before_create_new': create_ads_before_create_new_ad,
        # 'settings_right': settings_right_ad,

        # Login Register Template 
        'login_before_captcha': login_before_captcha_ad,
        'register_before_captcha': register_before_captcha_ad,
        
    }
    
    return render(request , "manager/adcodes.html", context)


@staff_member_required(login_url='error500')
def manager_update_horizontal_adcodes(request):
    if request.method == 'POST':
        home_before_stats = request.POST.get('home_before_stats')
        home_before_payment_proofs = request.POST.get('home_before_payment_proofs')
        website_top = request.POST.get('website_top')
        website_footer = request.POST.get('website_footer')
        dashboard_after_stats = request.POST.get('dashboard_after_stats')
        dashboard_before_referrals = request.POST.get('dashboard_before_referrals')
        withdraw_top = request.POST.get('withdraw_top')
        withdraw_before_captcha = request.POST.get('withdraw_before_captcha')
        settings_before_pass_reset = request.POST.get('settings_before_pass_reset')
        notifications_top = request.POST.get('notifications_top')
        notifications_before_pagination = request.POST.get('notifications_before_pagination')
        create_ads_before_create_new = request.POST.get('create_ads_before_create_new')

        Ads_code.objects.filter( code_tag = "home_before_stats" ).update(  
                    ads_code = home_before_stats,
                )
        Ads_code.objects.filter( code_tag = "home_before_payment_proofs" ).update(  
                    ads_code = home_before_payment_proofs,
                )
        Ads_code.objects.filter( code_tag = "website_top" ).update(  
                    ads_code = website_top,
                )
        Ads_code.objects.filter( code_tag = "website_footer" ).update(  
                    ads_code = website_footer,
                )
        Ads_code.objects.filter( code_tag = "dashboard_after_stats" ).update(  
                    ads_code = dashboard_after_stats,
                )
        Ads_code.objects.filter( code_tag = "dashboard_before_referrals" ).update(  
                    ads_code = dashboard_before_referrals,
                )
        Ads_code.objects.filter( code_tag = "withdraw_top" ).update(  
                    ads_code = withdraw_top,
                )
        Ads_code.objects.filter( code_tag = "withdraw_before_captcha" ).update(  
                    ads_code = withdraw_before_captcha,
                )
        Ads_code.objects.filter( code_tag = "settings_before_pass_reset" ).update(  
                    ads_code = settings_before_pass_reset,
                )
        Ads_code.objects.filter( code_tag = "notifications_top" ).update(  
                    ads_code = notifications_top,
                )
        Ads_code.objects.filter( code_tag = "notifications_before_pagination" ).update(  
                    ads_code = notifications_before_pagination,
                )
        Ads_code.objects.filter( code_tag = "create_ads_before_create_new" ).update(  
                    ads_code = create_ads_before_create_new,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_adcodes")
    
    return redirect("manager_adcodes")


@staff_member_required(login_url='error500')
def manager_update_vertical_adcodes(request):
    if request.method == 'POST':
        profile_left = request.POST.get('profile_left')
        profile_right = request.POST.get('profile_right')
        settings_left = request.POST.get('settings_left')
        settings_right = request.POST.get('settings_right')
        deposit_left = request.POST.get('deposit_left')
        deposit_right = request.POST.get('deposit_right')
        login_before_captcha = request.POST.get('login_before_captcha')
        register_before_captcha = request.POST.get('register_before_captcha')



        Ads_code.objects.filter( code_tag = "profile_left" ).update(  
                    ads_code = profile_left,
                )
        Ads_code.objects.filter( code_tag = "profile_right" ).update(  
                    ads_code = profile_right,
                )
        Ads_code.objects.filter( code_tag = "settings_left" ).update(  
                    ads_code = settings_left,
                )
        Ads_code.objects.filter( code_tag = "settings_right" ).update(  
                    ads_code = settings_right,
                )
        Ads_code.objects.filter( code_tag = "deposit_left" ).update(  
                    ads_code = deposit_left,
                )
        Ads_code.objects.filter( code_tag = "deposit_right" ).update(  
                    ads_code = deposit_right,
                )
        Ads_code.objects.filter( code_tag = "login_before_captcha" ).update(  
                    ads_code = login_before_captcha,
                )
        Ads_code.objects.filter( code_tag = "register_before_captcha" ).update(  
                    ads_code = register_before_captcha,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_adcodes")
    
    return redirect("manager_adcodes")
    


