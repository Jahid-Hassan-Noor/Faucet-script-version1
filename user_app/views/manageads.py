from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from django.core.paginator import Paginator
from django.db.models import Q
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def manageads(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    all_approved_ads = Ptc_ad.objects.filter( Q(user_uid = user_uid) & Q( is_approved = True )).order_by('ptc_views_left')
    paginator = Paginator(all_approved_ads, 15)
    page_number = request.GET.get('page')
    approved_ads = paginator.get_page(page_number)


    pending_ads = Ptc_ad.objects.filter( Q(user_uid = user_uid) & Q( is_approved = False ))


    context = { 
        'approved_ads': approved_ads,
        'pending_ads': pending_ads,
        }
    return render(request , "user/manageads.html", context)


@login_required(login_url='login')
def manager_delete_ptc_ads(request, uid):
    if request.method == 'POST':
        ptc_ad = Ptc_ad.objects.get(pk = uid)
        ptc_ad.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manageads")

    return redirect("error500")