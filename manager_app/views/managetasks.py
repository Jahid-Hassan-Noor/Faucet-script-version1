from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from user_app.models import Micro_task
from django.core.paginator import Paginator
from home.models import Profile

@staff_member_required(login_url='error500')
def manager_manage_tasks(request):
    all_approved_ads = Micro_task.objects.filter( is_approved = True ).order_by('views_left')
    paginator = Paginator(all_approved_ads, 15)
    page_number = request.GET.get('page')
    approved_tasks = paginator.get_page(page_number)
    context = { 
        'approved_tasks': approved_tasks,
        }
    
    return render(request , "manager/managetasks.html" , context)

@staff_member_required(login_url='error500')
def manager_pending_tasks(request):
    all_pending_ads = Micro_task.objects.filter( is_approved = False ).order_by('views_left')
    paginator = Paginator(all_pending_ads, 15)
    page_number = request.GET.get('page')
    pending_tasks = paginator.get_page(page_number)
    context = { 
        'pending_tasks': pending_tasks,
        }
    
    return render(request , "manager/pendingtasks.html" , context)


@staff_member_required(login_url='error500')
def manager_approve_task(request , uid):

    Micro_task.objects.filter( uid = uid ).update(
            is_approved = True ,
        )
    messages.success(request, "PTC Approved.")
    return redirect("manager_pending_tasks")



@staff_member_required(login_url='error500')
def manager_delete_task(request, uid):

    micro_task = Micro_task.objects.get(pk = uid)
    micro_task.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_manage_tasks")


@staff_member_required(login_url='error500')
def manager_delete_pending_task(request, uid):

    mt = Micro_task.objects.get(pk = uid)
    user_uid = mt.user_uid
    profile = Profile.objects.get(uid = user_uid)
    advertiser_balance = profile.advertiser_balance
    total_cost = mt.total_cost
    update_advertiser_balance = advertiser_balance + total_cost
                # Updating User Account
    Profile.objects.filter( uid = user_uid ).update(  
        advertiser_balance = update_advertiser_balance,
    )
    mt.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_pending_tasks")

