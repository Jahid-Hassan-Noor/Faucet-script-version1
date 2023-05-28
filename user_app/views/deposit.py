from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def deposit(request):
    profile = Profile.objects.get(user = request.user)

    # Getting User data from database
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)



    # Sending user data by context  
    context = { 
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
               }

    if request.method == 'POST':

        user_uid = request.POST.get('user-uid')
        transfer_coin_amount = request.POST.get('transfer-coin-amount')

        try:
            print(get_user_balance)
            transfer_coin_amount_int = float(transfer_coin_amount)
            print(transfer_coin_amount_int)
            if get_user_balance >= transfer_coin_amount_int:
                update_user_balance = get_user_balance - transfer_coin_amount_int
                update_advertiser_balance = get_user_advertiser_balance + transfer_coin_amount_int

                Profile.objects.filter( uid = user_uid ).update(  

                    balance = update_user_balance,
                    advertiser_balance = update_advertiser_balance,
                )
                messages.success(request, f"{transfer_coin_amount} coins have been transfered to your  balance.")
            else:
                messages.warning(request, "You don't have enough coins.")
            return HttpResponseRedirect(request.path_info)

        except Exception as e:
            messages.warning(request, "Enter a valid number, Not any letter.")
            return HttpResponseRedirect(request.path_info)



    return render(request , "user/deposit.html" , context)