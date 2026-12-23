from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature
from home.models import Setting

@staff_member_required(login_url='error500')
def manager_daily_bonus(request):
    feature_settings = Feature.objects.get( feature_name = "daily_bonus" )

        # Getting Settings 
    daily_coupon_reward_setting = Setting.objects.get( setting_name = "daily_coupon_reward" )
    coupon_to_token_setting = Setting.objects.get( setting_name = "coupon_to_token" )
    coupon_to_energy_setting = Setting.objects.get( setting_name = "coupon_to_energy" )
    exp_to_coupon_setting = Setting.objects.get( setting_name = "exp_to_coupon" )

    # Converting Settings Value 
    daily_coupon_reward = int(daily_coupon_reward_setting.setting_value)
    coupon_to_token = int(coupon_to_token_setting.setting_value)
    coupon_to_energy = int(coupon_to_energy_setting.setting_value)
    exp_to_coupon = int(exp_to_coupon_setting.setting_value)
    context = {
        "feature_settings": feature_settings,
        'daily_coupon_reward' : daily_coupon_reward,
        'coupon_to_token': coupon_to_token,
        'coupon_to_energy' : coupon_to_energy,
        'exp_to_coupon' : exp_to_coupon,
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

        Feature.objects.filter( feature_name = "daily_bonus" ).update(  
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

    return render(request , "manager/daily_bonus.html", context)




                    # Updating Daily Bonus Settings view

@staff_member_required(login_url='error500')
def manager_daily_bouns_settings(request):

    if request.method == 'POST':
        daily_coupon_reward = request.POST.get('daily_coupon_reward')
        coupon_to_token = request.POST.get('coupon_to_token')
        coupon_to_energy = request.POST.get('coupon_to_energy')
        exp_to_coupon = request.POST.get('exp_to_coupon')

        try:
            daily_coupon_reward = int(daily_coupon_reward)
            coupon_to_token = int(coupon_to_token)
            coupon_to_energy = int(coupon_to_energy)
            exp_to_coupon = int(exp_to_coupon)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_daily_bonus")

        
        Setting.objects.filter( setting_name = "daily_coupon_reward" ).update(  
                setting_value = daily_coupon_reward,
            )
        
        Setting.objects.filter( setting_name = "coupon_to_token" ).update(  
                setting_value = coupon_to_token,
            )

        Setting.objects.filter( setting_name = "coupon_to_energy" ).update(  
                setting_value = coupon_to_energy,
            )

        Setting.objects.filter( setting_name = "exp_to_coupon" ).update(  
                setting_value = exp_to_coupon,
            )

        messages.success(request, "New Lottery Started Successfully.")
        return redirect("manager_daily_bonus")
    return redirect("error500")

