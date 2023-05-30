from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from manager_app.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def ptc(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_exp = profile.exp

    # Getting Settings 
    ptc_status_setting = Feature.objects.get( feature_name = "ptc" )


    # Converting Settings Value 
    ptc_status = str(ptc_status_setting.is_on)


    context = { 
                'ptc_status' : ptc_status,

               }

    

    # if request.method == 'POST':
    #     current_time = request.POST.get('current-time')
    #     ptc_uid = request.POST.get('ptc-uid')


    #     update_last_faucet_claim = int(current_time)

        # Updating User Account
        # Profile.objects.filter( uid = ptc_uid ).update(  

        #     last_faucet_claim = update_last_faucet_claim,

        #     )

        # return HttpResponseRedirect(request.path_info)
  
    return render(request , "user/ptc.html", context)