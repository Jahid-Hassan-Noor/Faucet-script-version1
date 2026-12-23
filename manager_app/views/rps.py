from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature
from home.models import Setting


@staff_member_required(login_url='error500')
def manager_rps(request):
    feature_settings = Feature.objects.get( feature_name = "rps" )

    # RPS Settings 
    rps_token_setting = Setting.objects.get( setting_name = "rps_token_reward" )
    rps_energy_setting = Setting.objects.get( setting_name = "rps_energy_cost" )
    rps_exp_setting = Setting.objects.get( setting_name = "rps_exp_reward" )

    rps_token = rps_token_setting.setting_value
    rps_energy = rps_energy_setting.setting_value
    rps_exp = rps_exp_setting.setting_value


    context = {
        "feature_settings": feature_settings,
        'rps_token' : rps_token,
        'rps_energy' : rps_energy,
        'rps_exp' : rps_exp,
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

        Feature.objects.filter( feature_name = "rps" ).update(  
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

    return render(request , "manager/rps.html", context)


# Update RPS Settings


@staff_member_required(login_url='error500')
def manager_rps_settings(request):
    if request.method == 'POST':
        rps_token = request.POST.get('rps_token')
        rps_energy = request.POST.get('rps_energy')
        rps_exp = request.POST.get('rps_exp')

        try:
            rps_token = float(rps_token)
            rps_energy = float(rps_energy)
            rps_exp = int(rps_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_rps")
        

        
        Setting.objects.filter( setting_name = "rps_token_reward" ).update(  
                    setting_value = rps_token,
                )
        Setting.objects.filter( setting_name = "rps_energy_cost" ).update(  
                    setting_value = rps_energy,
                )
        Setting.objects.filter( setting_name = "rps_exp_reward" ).update(  
                    setting_value = rps_exp,
                )
        
        messages.success(request, "Updated Successfully.")
        return redirect("manager_rps")

    return redirect("manager_rps")

