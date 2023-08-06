from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Ads_code , Profile
from user_app.models import Ptc_ad
from manager_app.models import Feature , Ptc_option
from user_app.views.views_common_functions import bonus_percent_function


@login_required(login_url='login')
def createads(request):

    createads_status= Feature.objects.get( feature_name = "ptc" )

    createads_options = Ptc_option.objects.all()

        # Getting Ad-Codes
    create_ads_before_create_new_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
     
        # Ads-Codes 
    create_ads_before_create_new = create_ads_before_create_new_setting.ads_code


    context = {
        "createads_status": createads_status,
        "createads_options": createads_options,
        "create_ads_before_create_new": create_ads_before_create_new,
    }

    if request.method == 'POST':
        ptc_title = request.POST.get('ptc_title')
        ptc_description = request.POST.get('ptc_description')
        ptc_link = request.POST.get('ptc_link')
        ptc_option_name = request.POST.get('ptc_option_name')
        total_views = request.POST.get('total_views')

            # Getting user account access
        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        advertiser_balance = profile.advertiser_balance

        if ptc_option_name == "":
            messages.warning(request, "Please select an Ads option.")
            return HttpResponseRedirect(request.path_info)

        ptc_option_modal = Ptc_option.objects.get(option_name = ptc_option_name)
        minimum_views_modal = ptc_option_modal.minimum_views
        seconds_to_watch = ptc_option_modal.seconds_to_watch
        token_cost = ptc_option_modal.token_cost
        total_token_cost = ptc_option_modal.token_cost * int(total_views)
        owner_commission = ptc_option_modal.your_commission
        commission_amount = bonus_percent_function(token_cost, owner_commission)
        token_reward = round((token_cost - commission_amount), 2)
        update_advertiser_balance = advertiser_balance - total_token_cost

        if minimum_views_modal > int(total_views):
            messages.warning(request, f"Minimum views of this option is {minimum_views_modal}.")
            return HttpResponseRedirect(request.path_info)
        
        if total_token_cost > advertiser_balance:
            messages.warning(request, "You don't have enough tokens in your advertiser balance.")
            return HttpResponseRedirect(request.path_info)
        
        #Create new ptc
        create_new_ptc = Ptc_ad( 
            user_uid = user_uid,
            ptc_title = ptc_title,
            ptc_description = ptc_description,
            ptc_link = ptc_link,
            ptc_option_name = ptc_option_name,
            token_reward = token_reward,
            total_views = int(total_views),
            seconds_to_watch = seconds_to_watch,
            ptc_views_left = int(total_views),
            )
        create_new_ptc.save()
                # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  

            advertiser_balance = update_advertiser_balance,

        )
        messages.success(request, f"New PTC {ptc_title} has been created.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/createads.html", context )