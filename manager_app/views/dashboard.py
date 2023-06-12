from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *
from datetime import date, timedelta


@staff_member_required(login_url='error500')
def manager_dashboard(request):
    today = date.today()
    faucet = len(list(Faucet_history.objects.filter( faucet_claim_time__date = today )))
    autofaucet = len(list(Autofaucet_history.objects.filter( autofaucet_claim_time__date = today )))
    shortlinks = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = today )))
    offerwall = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = today )))
    ptc = len(list(Ptc_history.objects.filter( ptc_claim_time__date = today )))
    rps = len(list(Rps_history.objects.filter( rps_claim_time__date = today )))
    
    context = { 
                'faucet_claims' : faucet,
                'autofaucet_claims' : autofaucet,
                'shortlinks_claims' : shortlinks,
                'offerwall_claims' : offerwall,
                'ptc_claims' : ptc,
                'rps_claims' : rps,

               }
    return render(request , "manager/dashboard.html", context)
