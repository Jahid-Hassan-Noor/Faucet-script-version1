from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
# Create your views here.

@staff_member_required(login_url='error500')
def manager_dashboard(request):
    return render(request , "manager/dashboard.html")

@staff_member_required(login_url='error500')
def manager_withdrawals(request):
    return render(request , "manager/withdrawals.html")

@staff_member_required(login_url='error500')
def manager_currencies(request):
    return render(request , "manager/currencies.html")

@staff_member_required(login_url='error500')
def manager_faucet(request):
    return render(request , "manager/faucet.html")

@staff_member_required(login_url='error500')
def manager_autofaucet(request):
    return render(request , "manager/autofaucet.html")

@staff_member_required(login_url='error500')
def manager_shortlinks(request):
    return render(request , "manager/shortlinks.html")

@staff_member_required(login_url='error500')
def manager_offerwall(request):
    return render(request , "manager/offerwall.html")

@staff_member_required(login_url='error500')
def manager_ptc(request):
    return render(request , "manager/ptc.html")

@staff_member_required(login_url='error500')
def manager_createads(request):
    return render(request , "manager/createads.html")

@staff_member_required(login_url='error500')
def manager_manageads(request):
    return render(request , "manager/manageads.html")

@staff_member_required(login_url='error500')
def manager_profile(request):
    return render(request , "manager/profile.html")

@staff_member_required(login_url='error500')
def manager_settings(request):
    return render(request , "manager/settings.html")
