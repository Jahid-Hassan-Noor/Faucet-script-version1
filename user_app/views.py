from django.shortcuts import render
# from django.contrib.auth.models import User
# from django.contrib import messages
from django.contrib.auth.decorators import login_required
# from django.http import HttpResponseRedirect, HttpResponse
# from home.models import Profile

# Create your views here.

@login_required(login_url='login')
def dashboard(request):
    return render(request , "user/dashboard.html")

@login_required(login_url='login')
def withdraw(request):
    return render(request , "user/withdraw.html")

@login_required(login_url='login')
def faucet(request):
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
    return render(request , "user/profile.html")

@login_required(login_url='login')
def deposit(request):
    return render(request , "user/deposit.html")

@login_required(login_url='login')
def settings(request):
    return render(request , "user/settings.html")

@login_required(login_url='login')
def history(request):
    return render(request , "user/history.html")