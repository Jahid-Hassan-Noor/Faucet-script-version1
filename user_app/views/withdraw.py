from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from faucetpay.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def withdraw(request):

    instant_withdraw_status_setting = Feature.objects.get( feature_name = "instant withdraw" )

    instant_withdraw_options = Currency.objects.all()

    # Converting Settings Value 
    instant_withdraw_status = str(instant_withdraw_status_setting.is_on)

    context = {
        "instant_withdraw_status": instant_withdraw_status,
        "instant_withdraw_options": instant_withdraw_options,
    }

    if request.method == 'POST':
        address = request.POST.get('address')
        amount = request.POST.get('amount')
        currency = request.POST.get('currency')

            # Getting user account access
        profile = Profile.objects.get(user = request.user)
        user_username = profile.user

        if currency == "":
            messages.warning(request, "Please select a Currency.")
            return HttpResponseRedirect(request.path_info)

        ptc_option_modal = Ptc_option.objects.get(option_name = ptc_option_name)
        minimum_views_modal = ptc_option_modal.minimum_views
        seconds_to_watch = ptc_option_modal.seconds_to_watch
        coin_cost = ptc_option_modal.coin_cost
        total_coin_cost = ptc_option_modal.coin_cost * int(total_views)
        owner_commission = ptc_option_modal.your_commission
        commission_amount = bonus_percent_function(coin_cost, owner_commission)
        coin_reward = round((coin_cost - commission_amount), 2)
        update_advertiser_balance = advertiser_balance - total_coin_cost

        if minimum_views_modal > int(total_views):
            messages.warning(request, f"Minimum views of this option is {minimum_views_modal}.")
            return HttpResponseRedirect(request.path_info)
        
        if total_coin_cost > advertiser_balance:
            messages.warning(request, "You don't have enough coins in your advertiser balance.")
            return HttpResponseRedirect(request.path_info)
        
        #Create new ptc
        create_new_request = Withdraw_request( 
            user_username = user_username,
            ptc_title = ptc_title,
            ptc_description = ptc_description,
            ptc_link = ptc_link,
            ptc_option_name = ptc_option_name,
            coin_reward = coin_reward,
            total_views = int(total_views),
            seconds_to_watch = seconds_to_watch,
            ptc_views_left = total_views,
            )
        create_new_request.save()
                # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  

            advertiser_balance = update_advertiser_balance,

        )
        messages.success(request, "Withdraw request sent successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/withdraw.html" ,  context)

@login_required(login_url='login')
def withdraw_request(request):

    return render(request , "user/withdraw.html")