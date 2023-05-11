from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.sites.shortcuts import get_current_site
from unixtimestampfield.fields import UnixTimeStampField
from datetime import datetime
# from django.http import HttpResponseRedirect, HttpResponse
from home.models import Profile
import time

# Create your views here.

@login_required(login_url='login')
def dashboard(request):
    profile = Profile.objects.get(user = request.user)
    current_site = get_current_site(request)
    my_referrals = profile.get_referred_porfiles()
    context = { 'my_referrals': my_referrals,
                'current_site' : current_site,
               }
    return render(request , "user/dashboard.html" , context)

@login_required(login_url='login')
def withdraw(request):

    return render(request , "user/withdraw.html")

@login_required(login_url='login')
def faucet(request):
    profile = Profile.objects.get(user = request.user)
    # user_id = Profile.objects.get(uid = request.uid)
    # last_faucet_claim = int(profile.last_faucet_claim)
    # unix_time = last_faucet_claim
    # current_time = UnixTimeStampField


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')
        # username = request.POST.get('username')
        last_faucet_claim = int(profile.last_faucet_claim)
        faucet_wait = int(profile.faucet_wait)
        update_faucet_claim = int(current_time) + 300
        # print(update_faucet_claim)
        # print(current_time)

        # update_profile = Profile.objects.update(  last_faucet_claim = update_faucet_claim )
        Profile.objects.filter( uid = user_uid ).update(  faucet_wait = update_faucet_claim )
        print(last_faucet_claim)
        print(faucet_wait)
        # update_profile.save()
        
        
    return render(request , "user/faucet.html")

@login_required(login_url='login')
def autofaucet(request):
    return render(request , "user/autofaucet.html")

@login_required(login_url='login')
def shortlinks(request):
    return render(request , "user/shortlinks.html")

@login_required(login_url='login')
def offerwall(request):
    return render(request , "user/offerwall.html")

@login_required(login_url='login')
def ptc(request):
    return render(request , "user/ptc.html")

@login_required(login_url='login')
def createads(request):
    return render(request , "user/createads.html")

@login_required(login_url='login')
def manageads(request):
    return render(request , "user/manageads.html")

@login_required(login_url='login')
def profile(request):
    return render(request , "user/profile.html" )

@login_required(login_url='login')
def deposit(request):
    return render(request , "user/deposit.html")

@login_required(login_url='login')
def settings(request):
    return render(request , "user/settings.html")

@login_required(login_url='login')
def history(request):
    return render(request , "user/history.html")