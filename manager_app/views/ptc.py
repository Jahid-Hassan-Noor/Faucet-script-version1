from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import iFrame_option, Window_option, Feature
from home.models import Setting


@staff_member_required(login_url='error500')
def manager_ptc(request):
    feature_settings = Feature.objects.get( feature_name = "ptc" )

    iframe_ads_options = iFrame_option.objects.all()
    window_ads_options = Window_option.objects.all()

    ptc_exp_setting = Setting.objects.get( setting_name = "ptc_exp_reward" )
    extraptc_exp_setting = Setting.objects.get( setting_name = "extraptc_exp" )
    offerwallme_status_setting = Setting.objects.get( setting_name = "offerwallme_status" )
    offerwallme_ptcapi_setting = Setting.objects.get( setting_name = "offerwallme_ptcapi" )
    offerwallme_api_key_setting = Setting.objects.get( setting_name = "offerwallme_api_key" )
    offerwallme_secret_key_setting = Setting.objects.get( setting_name = "offerwallme_secret_key" )
    bitcotasks_status_setting = Setting.objects.get( setting_name = "bitcotasks_status" )
    bitcotasks_ptcapi_setting = Setting.objects.get( setting_name = "bitcotasks_ptcapi" )
    bitcotasks_api_key_setting = Setting.objects.get( setting_name = "bitcotasks_api_key" )
    bitcotasks_secret_key_setting = Setting.objects.get( setting_name = "bitcotasks_secret_key" )
    

    # Converting Settings Value 
    ptc_exp = ptc_exp_setting.setting_value
    extraptc_exp = int(extraptc_exp_setting.setting_value)
    offerwallme_status = offerwallme_status_setting.setting_value
    bitcotasks_status = bitcotasks_status_setting.setting_value
    offerwallme_ptcapi = offerwallme_ptcapi_setting.setting_value
    offerwallme_api_key = offerwallme_api_key_setting.setting_value
    offerwallme_secret_key = offerwallme_secret_key_setting.setting_value
    bitcotasks_ptcapi = bitcotasks_ptcapi_setting.setting_value
    bitcotasks_api_key = bitcotasks_api_key_setting.setting_value
    bitcotasks_secret_key = bitcotasks_secret_key_setting.setting_value

    context = {
        "feature_settings": feature_settings,
        "iframe_ads_options": iframe_ads_options,
        "window_ads_options": window_ads_options,
        "ptc_exp" : ptc_exp,
        "extraptc_exp" : extraptc_exp,
        "offerwallme_status" : offerwallme_status,
        "bitcotasks_status" : bitcotasks_status,
        "offerwallme_ptcapi" : offerwallme_ptcapi,
        "offerwallme_api_key" : offerwallme_api_key,
        "offerwallme_secret_key" : offerwallme_secret_key,
        "bitcotasks_ptcapi" : bitcotasks_ptcapi,
        "bitcotasks_api_key" : bitcotasks_api_key,
        "bitcotasks_secret_key" : bitcotasks_secret_key,
    }

    if request.method == 'POST':
        ptc_exp = request.POST.get('ptc_exp')
        feature_checkbox = request.POST.get('feature_checkbox')
        feature_title = request.POST.get('feature_title')
        feature_description = request.POST.get('feature_description')
        feature_top_ads = request.POST.get('feature_top_ads')
        feature_bottom_ads = request.POST.get('feature_bottom_ads')
        feature_left_ads = request.POST.get('feature_left_ads')
        feature_right_ads = request.POST.get('feature_right_ads')

        checkbox_value = feature_checkbox == "on"

        try:
            ptc_exp = int(ptc_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount. PTC Exp Reward should be an Integer.")
            return HttpResponseRedirect(request.path_info)

        Feature.objects.filter( feature_name = "ptc" ).update(  
                    is_on = checkbox_value,
                    feature_title = feature_title,
                    feature_description = feature_description,
                    top_ads = feature_top_ads,
                    bottom_ads = feature_bottom_ads,
                    left_ads = feature_left_ads,
                    right_ads = feature_right_ads,
                )
        Setting.objects.filter( setting_name = "ptc_exp_reward" ).update(  
                    setting_value = ptc_exp,
                )

        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/ptc.html", context)


                    # PTC Options handler

@staff_member_required(login_url='error500')
def manager_ptc_options(request):

    if request.method == 'POST':
        ad_type = request.POST.get('ad_type')
        option_name = request.POST.get('option_name')
        your_commission = request.POST.get('your_commission')
        minimum_views = request.POST.get('minimum_views')
        seconds_to_watch = request.POST.get('seconds_to_watch')
        token_cost = request.POST.get('token_cost')

        if ad_type == "iframe":

            option_name_check = iFrame_option.objects.filter(option_name = option_name)

            if option_name_check.exists():
                messages.error(request, "This option name is already taken.")
                return redirect("manager_ptc")
                
            #Create the option
            create_ptc_option = iFrame_option( 
                option_name = option_name,
                your_commission = int(your_commission),
                minimum_views = int(minimum_views),
                seconds_to_watch = int(seconds_to_watch),
                token_cost = float(token_cost),
            )
            create_ptc_option.save()

            messages.success(request, "Created Successfully.")
            return redirect("manager_ptc")
        

        else:

            option_name_check = Window_option.objects.filter(option_name = option_name)

            if option_name_check.exists():
                messages.error(request, "This option name is already taken.")
                return redirect("manager_ptc")
                
            #Create the option
            create_ptc_option = Window_option( 
                option_name = option_name,
                your_commission = int(your_commission),
                minimum_views = int(minimum_views),
                seconds_to_watch = int(seconds_to_watch),
                token_cost = float(token_cost),
            )
            create_ptc_option.save()

            messages.success(request, "Created Successfully.")
            return redirect("manager_ptc")

    return redirect("manager_ptc")


@staff_member_required(login_url='error500')
def manager_ptc_option_delete(request, ad_type, uid):
    if request.method == 'POST':
        if ad_type == "iframe":
            pi = iFrame_option.objects.get(pk = uid)
            pi.delete()
        else:
            pi = Window_option.objects.get(pk = uid)
            pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_ptc")
    return redirect("error500")


@staff_member_required(login_url='error500')
def manager_extraptc_update_settings(request):
    if request.method == 'POST':
        extraptc_exp = request.POST.get('extraptc_exp')
        bitcotasks_status = request.POST.get('bitcotasks_status')
        offerwallme_status = request.POST.get('offerwallme_status')
        bitcotasks_ptcapi = request.POST.get('bitcotasks_ptcapi')
        bitcotasks_api_key = request.POST.get('bitcotasks_api_key')
        offerwallme_ptcapi = request.POST.get('offerwallme_ptcapi')
        offerwallme_api_key = request.POST.get('offerwallme_api_key')
        offerwallme_secret_key = request.POST.get('offerwallme_secret_key')
        bitcotasks_secret_key = request.POST.get('bitcotasks_secret_key')


        try:
            extraptc_exp = int(extraptc_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_ptc")
        

        Setting.objects.filter( setting_name = "bitcotasks_status" ).update(  
                    setting_value = bitcotasks_status,
                )
        Setting.objects.filter( setting_name = "offerwallme_status" ).update(  
                    setting_value = offerwallme_status,
                )
        Setting.objects.filter( setting_name = "bitcotasks_ptcapi" ).update(  
                    setting_value = bitcotasks_ptcapi,
                )
        Setting.objects.filter( setting_name = "bitcotasks_api_key" ).update(  
                    setting_value = bitcotasks_api_key,
                )
        Setting.objects.filter( setting_name = "bitcotasks_secret_key" ).update(  
                    setting_value = bitcotasks_secret_key,
                )
        Setting.objects.filter( setting_name = "offerwallme_ptcapi" ).update(  
                    setting_value = offerwallme_ptcapi,
                )
        Setting.objects.filter( setting_name = "offerwallme_api_key" ).update(  
                    setting_value = offerwallme_api_key,
                )
        Setting.objects.filter( setting_name = "offerwallme_secret_key" ).update(  
                    setting_value = offerwallme_secret_key,
                )

        messages.success(request, "Updated Successfully.")
        return redirect("manager_ptc")
    return redirect("error500")
