from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature
from datetime import date
from django.db.models import Q
from user_app.models import Faucet_history, Invalid_faucet_claim
from home.models import Setting
# from itertools import islice
# from django.core.paginator import Paginator



@staff_member_required(login_url='error500')
def manager_faucet(request):
    feature_settings = Feature.objects.get( feature_name = "faucet" )

           # Defining dates
    today = date.today()
    faucet_claims_today = list((Faucet_history.objects.filter( faucet_claim_time__date = today )).values("user"))
    faucet_uid_dict = dict(enumerate(faucet_claims_today))

    faucet_extra_captcha_setting = Setting.objects.get( setting_name = "faucet_extra_captcha" )
    max_faucet_claims_per_day_setting = Setting.objects.get( setting_name = "max_faucet_claims_per_day" )
    max_invalid_faucet_claims_setting = Setting.objects.get( setting_name = "max_invalid_faucet_claims" )
    lock_profile_faucet_setting = Setting.objects.get( setting_name = "lock_profile_faucet" )
    faucet_token_setting = Setting.objects.get( setting_name = "faucet_token" )
    faucet_wait_setting = Setting.objects.get( setting_name = "faucet_wait" )
    faucet_exp_setting = Setting.objects.get( setting_name = "faucet_exp" )

        # Converting Settings Value 
    faucet_extra_captcha = faucet_extra_captcha_setting.setting_value
    max_faucet_claims_per_day = max_faucet_claims_per_day_setting.setting_value
    max_invalid_faucet_claims = max_invalid_faucet_claims_setting.setting_value
    lock_profile_faucet = lock_profile_faucet_setting.setting_value
    faucet_token = faucet_token_setting.setting_value
    faucet_wait = faucet_wait_setting.setting_value
    faucet_exp = faucet_exp_setting.setting_value

    available_faucets = []
    try:
        for id in faucet_uid_dict:
            for uid in faucet_uid_dict[id]:
                claimed_already = faucet_uid_dict[id][uid]
                available_faucets.append(claimed_already)
    except Exception as e:
        available_faucets = []
    users = set(available_faucets)

    f_dict = {}
    for i in users:
        faucet_claims = len(Faucet_history.objects.filter( Q(faucet_claim_time__date = today ) & Q(user = i)))
        f_dict[i] = faucet_claims

    sorted_data = dict(sorted(f_dict.items(), key=lambda item: item[1], reverse=True))
    # first_10_data = dict(islice(sorted_data.items(), 10))

    context = {
        "feature_settings": feature_settings,
        "extra_captcha": faucet_extra_captcha,
        "max_faucet_claims_per_day": max_faucet_claims_per_day,
        "max_invalid_faucet_claims": max_invalid_faucet_claims,
        "lock_profile_faucet": lock_profile_faucet,
        "faucet_token": faucet_token,
        "faucet_wait": faucet_wait,
        "faucet_exp": faucet_exp,
        'faucet_claims_today': sorted_data,
    }
    if request.method == 'POST':
        feature_checkbox = request.POST.get('feature_checkbox')
        feature_title = request.POST.get('feature_title')
        feature_description = request.POST.get('feature_description')
        feature_top_ads = request.POST.get('feature_top_ads')
        feature_bottom_ads = request.POST.get('feature_bottom_ads')
        feature_left_ads = request.POST.get('feature_left_ads')
        feature_right_ads = request.POST.get('feature_right_ads')

        checkbox_value = feature_checkbox == "on"

        Feature.objects.filter( feature_name = "faucet" ).update(  
                    is_on = checkbox_value,
                    feature_title = feature_title,
                    feature_description = feature_description,
                    top_ads = feature_top_ads,
                    bottom_ads = feature_bottom_ads,
                    left_ads = feature_left_ads,
                    right_ads = feature_right_ads,
                )


        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/faucet.html", context)




# Update Faucet Settings 

@staff_member_required(login_url='error500')
def manager_update_faucet_settings(request):
    if request.method == 'POST':
        faucet_extra_captchax = request.POST.get('extra_captcha')
        max_faucet_claims_per_day = request.POST.get('max_faucet_claims_per_day')
        max_invalid_faucet_claims = request.POST.get('max_invalid_faucet_claims')
        lock_profile_faucet = request.POST.get('lock_profile_faucet')
        faucet_token = request.POST.get('faucet_token')
        faucet_wait = request.POST.get('faucet_wait')
        faucet_exp = request.POST.get('faucet_exp')
        

        try:
            max_faucet_claims_per_day = int(max_faucet_claims_per_day)
            max_invalid_faucet_claims = int(max_invalid_faucet_claims)
            lock_profile_faucet = int(lock_profile_faucet)
            faucet_token = float(faucet_token)
            faucet_wait = int(faucet_wait)
            faucet_exp = int(faucet_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_faucet")
        

        Setting.objects.filter( setting_name = "faucet_extra_captcha" ).update(
                    setting_value = faucet_extra_captchax
                )
        Setting.objects.filter( setting_name = "max_faucet_claims_per_day" ).update(  
                    setting_value = max_faucet_claims_per_day,
                )
        Setting.objects.filter( setting_name = "max_invalid_faucet_claims" ).update(  
                    setting_value = max_invalid_faucet_claims,
                )
        Setting.objects.filter( setting_name = "lock_profile_faucet" ).update(  
                    setting_value = lock_profile_faucet,
                )
        Setting.objects.filter( setting_name = "faucet_token" ).update(  
                    setting_value = faucet_token,
                )
        Setting.objects.filter( setting_name = "faucet_wait" ).update(  
                    setting_value = faucet_wait,
                )
        Setting.objects.filter( setting_name = "faucet_exp" ).update(  
                    setting_value = faucet_exp,
                )
        
        today = date.today()
        invalid_claims_logs = Invalid_faucet_claim.objects.filter( ~Q(claim_time__date = today) )
        for i in invalid_claims_logs:
            i.delete()
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_faucet")
    
    return redirect("manager_faucet")

