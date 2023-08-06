from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Ads_code
from user_app.models import Ptc_ad
from manager_app.models import Feature
from django.core.paginator import Paginator
from django.db.models import Q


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
    ptc_ad.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manageads")