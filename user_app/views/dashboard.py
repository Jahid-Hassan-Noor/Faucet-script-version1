from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from home.models import Profile, Ads_code
from user_app.views.views_common_functions import convert_userdata_in_MK


@login_required(login_url='login')
def dashboard(request):
    profile = Profile.objects.get(user = request.user)

    # Getting User data from database
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance
    get_user_energy = profile.energy

    
        # Getting Ad-Codes
    dashboard_after_stats_setting = Ads_code.objects.get( code_tag = "dashboard_after_stats" )
    dashboard_before_referrals_setting = Ads_code.objects.get( code_tag = "dashboard_before_referrals" )

                
        # Ads-Codes 
    dashboard_after_stats = dashboard_after_stats_setting.ads_code
    dashboard_before_referrals = dashboard_before_referrals_setting.ads_code


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)
    energy = convert_userdata_in_MK(get_user_energy)
    

    # Sending user data by context  
    context = { 
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
                'energy' : energy,
                'dashboard_after_stats' : dashboard_after_stats,
                'dashboard_before_referrals' : dashboard_before_referrals,
               }

    return render(request , "user/dashboard.html" , context)