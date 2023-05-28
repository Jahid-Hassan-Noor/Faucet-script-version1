from django.shortcuts import render
import json
import urllib.request
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def shortlinks(request):
    # Getting user account access
    # profile = Profile.objects.get(user = request.user)
    # user_uid = profile.uid

    
    # # Name Settings 
    # shortlinks_status_get = "shortlinks_status"

    # # Getting Settings 
    # shortlinks_status_setting = Setting.objects.get( setting_name = shortlinks_status_get )


    # # Converting Settings Value 
    # shortlinks_status = shortlinks_status_setting.setting_value


    # context = { 
    #             'shortlinks_status' : shortlinks_status,

    #            }


    long_url = urllib.parse.quote('https://www.epochconverter.com/')
    api_token = '0bed994ba0fbd27e4f32796de0e3ae7df6409a88'
    api_url = f"https://fc.lc/api?api={api_token}&url={long_url}"
    # try:
    with urllib.request.urlopen(api_url) as response:
        result = json.loads(response.read().decode('utf-8'))
    if result["status"] == 'error':
        return HttpResponse(result["message"])
    else:
        return HttpResponse(result["shortenedUrl"])
    # return render(request , "user/shortlinks.html", context)
    # except Exception as e:
    #     return HttpResponse(f"An error occurred: {str(e)}")
    


    # if request.method == 'POST':
    #     current_time = request.POST.get('current-time')
    #     shortlink_uid = request.POST.get('shortlink-uid')


    #     update_last_faucet_claim = int(current_time)

    #     # Updating User Account
    #     Profile.objects.filter( uid = shortlink_uid ).update(  

    #         last_faucet_claim = update_last_faucet_claim,

    #         )

    #     return HttpResponseRedirect(request.path_info)
  
    # return render(request , "user/shortlinks.html", context)


