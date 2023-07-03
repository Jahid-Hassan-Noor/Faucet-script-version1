from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
# from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *
from django.core.paginator import Paginator


@staff_member_required(login_url='error500')
def manager_security(request):
    all_ips = Blocked_ip.objects.all().order_by('id')
    paginator = Paginator(all_ips, 50)
    page_number = request.GET.get('page')
    ips = paginator.get_page(page_number)
    context = { 
        'ips': ips,
        }
    
    return render(request , "manager/security.html" , context)


@staff_member_required(login_url='error500')
def manager_block_ip(request):
    if request.method == 'POST':
        ip = request.POST.get('ip')
            #Block the IP Address
        block_ip = Blocked_ip( ip_address = ip )
        block_ip.save()
        messages.success(request, "Blocked Successfully.")
        return redirect("manager_security")
    
    return render(request , "manager/settings.html")


@staff_member_required(login_url='error500')
def manager_unblock_ip(request , id):
    if request.method == 'POST':
        ip = Blocked_ip.objects.get(pk = id)
        ip.delete()
        messages.success(request, "Unblocked Successfully.")
        return redirect("manager_security")

    return redirect("error500")

@staff_member_required(login_url='error500')
def manager_search_ip(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        get_ips = Blocked_ip.objects.filter( ip_address__startswith = search ).order_by('id')
        paginator = Paginator(get_ips, 50)
        page_number = request.GET.get('page')
        ips = paginator.get_page(page_number)
        context = { 
            'ips': ips,
            }
        return render(request , "manager/search_ips.html", context)
    return render(request , "manager/search_ips.html")