from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import Ads_code, Profile, Setting
from user_app.models import Ptc_ad
from manager_app.models import Feature, iFrame_option, Window_option
from user_app.views.views_common_functions import bonus_percent_function


@login_required(login_url='login')
def createads(request):

    createads_status= Feature.objects.get( feature_name = "ptc" )

    iframe_ads_options = iFrame_option.objects.all()
    window_ads_options = Window_option.objects.all()

        # Getting Ad-Codes
    create_ads_before_create_new_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
     
        # Ads-Codes 
    create_ads_before_create_new = create_ads_before_create_new_setting.ads_code


    context = {
        "createads_status": createads_status,
        "iframe_ads_options": iframe_ads_options,
        "window_ads_options": window_ads_options,
        "create_ads_before_create_new": create_ads_before_create_new,
    }

    if request.method == 'POST':
        ad_type = request.POST.get('ad_type')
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
        
        if ad_type == "iframe":
            try:
                ptc_option = iFrame_option.objects.get(option_name = ptc_option_name)
            except Exception as e:
                messages.warning(request, f"Selected Option {ptc_option_name} is not found.")
                return HttpResponseRedirect(request.path_info)
            
        elif ad_type == "window":
            try:
                ptc_option = Window_option.objects.get(option_name = ptc_option_name)
            except Exception as e:
                messages.warning(request, f"Selected Option {ptc_option_name} is not found.")
                return HttpResponseRedirect(request.path_info)
        else:
            messages.warning(request, "Something went wronge, Please try again.")
            return HttpResponseRedirect(request.path_info)
        
        minimum_views = ptc_option.minimum_views
        seconds_to_watch = ptc_option.seconds_to_watch
        token_cost = ptc_option.token_cost
        total_token_cost = ptc_option.token_cost * int(total_views)
        owner_commission = ptc_option.your_commission
        commission_amount = bonus_percent_function(token_cost, owner_commission)
        token_reward = int(token_cost - commission_amount)
        update_advertiser_balance = advertiser_balance - total_token_cost

        if minimum_views > int(total_views):
            messages.warning(request, f"Minimum views of this option is {minimum_views}.")
            return HttpResponseRedirect(request.path_info)
        
        if total_token_cost > advertiser_balance:
            messages.warning(request, f"Total cost of this PTC Ad is {total_token_cost}.You don't have enough tokens in your advertiser balance.")
            return HttpResponseRedirect(request.path_info)
        
        instant_ptc_approval_setting = Setting.objects.get( setting_name = "instant_ptc_approval" )
        instant_ptc_approval = instant_ptc_approval_setting.setting_value

        if instant_ptc_approval == "on":
            is_approved = True
        else:
            is_approved = False
        
        #Create new ptc
        create_new_ptc = Ptc_ad(
            is_approved = is_approved,
            ad_type = ad_type,
            user_uid = user_uid,
            ptc_title = ptc_title,
            ptc_description = ptc_description,
            ptc_link = ptc_link,
            ptc_option_name = ptc_option_name,
            token_reward = token_reward,
            total_views = int(total_views),
            total_cost = total_token_cost,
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




@login_required(login_url='login')
def manageads(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    all_approved_ads = Ptc_ad.objects.filter( Q(user_uid = user_uid) & Q( is_approved = True )).order_by('ptc_views_left')
    paginator = Paginator(all_approved_ads, 15)
    page_number = request.GET.get('page')
    approved_ads = paginator.get_page(page_number)


    pending_ads = Ptc_ad.objects.filter( Q(user_uid = user_uid) & Q( is_approved = False ))
    manageads_status= Feature.objects.get( feature_name = "ptc" )
    
        # Getting Ad-Codes
    create_ads_before_create_new_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
    
        # Ads-Codes 
    create_ads_before_create_new = create_ads_before_create_new_setting.ads_code

    context = { 
        'approved_ads': approved_ads,
        'pending_ads': pending_ads,
        "manageads_status": manageads_status,
        "create_ads_before_create_new": create_ads_before_create_new,
        }
    return render(request , "user/manageads.html", context)


@login_required(login_url='login')
def delete_ptc_ads(request, uid):

    ptc_ad = Ptc_ad.objects.get(pk = uid)
    user_uid = ptc_ad.user_uid
    profile = Profile.objects.get(uid = user_uid)
    advertiser_balance = profile.advertiser_balance
    total_cost = ptc_ad.total_cost
    total_views = ptc_ad.total_views
    views_left = ptc_ad.ptc_views_left
    if total_views == views_left:
        update_advertiser_balance = advertiser_balance + total_cost
                    # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  
            advertiser_balance = update_advertiser_balance,
        )
    ptc_ad.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manageads")