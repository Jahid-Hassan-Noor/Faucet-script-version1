from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from user_app.models import *
from datetime import date


@staff_member_required(login_url='error500')
def manager_dashboard(request):
    today = date.today()
    manual_faucet = len(list(Manual_faucet_history.objects.filter( manual_faucet_claim_time__date = today )))
    short_faucet = len(list(Short_faucet_history.objects.filter( short_faucet_claim_time__date = today )))
    auto_faucet = len(list(Auto_faucet_history.objects.filter( auto_faucet_claim_time__date = today )))
    shortlinks = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = today )))
    offerwall = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = today )))
    ptc = len(list(Ptc_history.objects.filter( ptc_claim_time__date = today )))
    rps = len(list(Rps_history.objects.filter( rps_claim_time__date = today )))
    
    context = { 
                'manual_faucet_claims' : manual_faucet,
                'short_faucet_claims' : short_faucet,
                'auto_faucet_claims' : auto_faucet,
                'shortlinks_claims' : shortlinks,
                'offerwall_claims' : offerwall,
                'ptc_claims' : ptc,
                'rps_claims' : rps,

               }
    return render(request , "manager/dashboard.html", context)
