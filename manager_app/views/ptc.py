from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from manager_app.models import *
from user_app.views.views_common_functions import *


@staff_member_required(login_url='error500')
def manager_ptc(request):
    feature_settings = Feature.objects.get( feature_name = "ptc" )

    ptc_options = Ptc_option.objects.all()


    context = {
        "feature_settings": feature_settings,
        "ptc_options": ptc_options,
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

        Feature.objects.filter( feature_name = "ptc" ).update(  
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

    return render(request , "manager/ptc.html", context)


                    # PTC Options handler

@staff_member_required(login_url='error500')
def manager_ptc_options(request):

    if request.method == 'POST':
        option_name = request.POST.get('option_name')
        your_commission = request.POST.get('your_commission')
        minimum_views = request.POST.get('minimum_views')
        seconds_to_watch = request.POST.get('seconds_to_watch')
        coin_cost = request.POST.get('coin_cost')

        option_name_check = Ptc_option.objects.filter(option_name = option_name)

        if option_name_check.exists():
            messages.error(request, "This option name is already taken.")
            return redirect("manager_ptc")
        #Create the log
        create_ptc_option = Ptc_option( 
            option_name = option_name,
            your_commission = int(your_commission),
            minimum_views = int(minimum_views),
            seconds_to_watch = int(seconds_to_watch),
            coin_cost = float(coin_cost),
        )
        create_ptc_option.save()

        messages.success(request, "Created Successfully.")
        return redirect("manager_ptc")
    return redirect("manager_ptc")


@staff_member_required(login_url='error500')
def manager_ptc_option_delete(request, uid):
    if request.method == 'POST':
        pi = Ptc_option.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_ptc")
    return redirect("error500")
