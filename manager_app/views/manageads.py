from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from user_app.models import Ptc_ad
from django.core.paginator import Paginator
from home.models import Profile

@staff_member_required(login_url='error500')
def manager_manage_ads(request):
    all_approved_ads = Ptc_ad.objects.filter( is_approved = True ).order_by('ptc_views_left')
    paginator = Paginator(all_approved_ads, 15)
    page_number = request.GET.get('page')
    approved_ads = paginator.get_page(page_number)
    context = { 
        'approved_ads': approved_ads,
        }
    
    return render(request , "manager/manageads.html" , context)

@staff_member_required(login_url='error500')
def manager_pending_ads(request):
    all_pending_ads = Ptc_ad.objects.filter( is_approved = False ).order_by('ptc_views_left')
    paginator = Paginator(all_pending_ads, 15)
    page_number = request.GET.get('page')
    pending_ads = paginator.get_page(page_number)
    context = { 
        'pending_ads': pending_ads,
        }
    
    return render(request , "manager/pendingads.html" , context)


@staff_member_required(login_url='error500')
def manager_approve_ptc_ads(request , uid):

    Ptc_ad.objects.filter( uid = uid ).update(
            is_approved = True ,
        )
    messages.success(request, "PTC Approved.")
    return redirect("manager_pending_ads")



@staff_member_required(login_url='error500')
def manager_delete_ptc_ads(request, uid):

    ptc_ad = Ptc_ad.objects.get(pk = uid)
    ptc_ad.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_manage_ads")


@staff_member_required(login_url='error500')
def manager_delete_pending_ptc_ads(request, uid):

    ptc_ad = Ptc_ad.objects.get(pk = uid)
    user_uid = ptc_ad.user_uid
    profile = Profile.objects.get(uid = user_uid)
    advertiser_balance = profile.advertiser_balance
    total_cost = ptc_ad.total_cost
    update_advertiser_balance = advertiser_balance + total_cost
                # Updating User Account
    Profile.objects.filter( uid = user_uid ).update(  
        advertiser_balance = update_advertiser_balance,
    )
    ptc_ad.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_pending_ads")

