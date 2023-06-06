from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from manager_app.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def createads(request):
    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid

    createads_status_setting = Feature.objects.get( feature_name = "ptc" )

    createads_options = Ptc_option.objects.all()

    # Converting Settings Value 
    createads_status = str(createads_status_setting.is_on)

    context = {
        "createads_status": createads_status,
        "createads_options": createads_options,
    }

    if request.method == 'POST':
        ptc_title = request.POST.get('ptc_title')
        ptc_description = request.POST.get('ptc_description')
        ptc_link = request.POST.get('ptc_link')
        ptc_option_name = request.POST.get('ptc_option_name')
        total_views = request.POST.get('total_views')

        if ptc_option_name == "":
            messages.warning(request, "Please select a Ads option.")
            return HttpResponseRedirect(request.path_info)

        ptc_option_modal = Ptc_option.objects.get(option_name = ptc_option_name)
        minimum_views_modal = ptc_option_modal.minimum_views
        seconds_to_watch = ptc_option_modal.seconds_to_watch
        coin_cost = ptc_option_modal.coin_cost
        owner_commission = ptc_option_modal.your_commission
        commission_amount = bonus_percent_function(coin_cost, owner_commission)
        coin_reward = round((coin_cost - commission_amount), 2)

        if minimum_views_modal > int(total_views):
            messages.warning(request, f"Minimum views of this option is {minimum_views_modal}.")
            return HttpResponseRedirect(request.path_info)
        
        #Create new ptc
        create_new_ptc = Ptc_ad( 
            user_uid = user_uid,
            ptc_title = ptc_title,
            ptc_description = ptc_description,
            ptc_link = ptc_link,
            ptc_option_name = ptc_option_name,
            coin_reward = coin_reward,
            total_views = total_views,
            seconds_to_watch = seconds_to_watch,
            ptc_views_left = total_views,
            )
        create_new_ptc.save()
        messages.success(request, f"New PTC {ptc_title} has been created.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/createads.html", context )