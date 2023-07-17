from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from manager_app.models import *
from user_app.models import *
from django.core.paginator import Paginator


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
    return redirect("manager_pending_ads")

