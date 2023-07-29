from manager_app.models import *
from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from manager_app.coingecko import get_crypto_price

@staff_member_required(login_url='error500')
def manager_currencies(request):
    currencies = Available_currency.objects.all()


    context = {
        "currencies": currencies,
    }
    
    return render(request , "manager/currencies.html" , context)


                    # PTC Options handler

@staff_member_required(login_url='error500')
def manager_update_currencies(request, uid):

    if request.method == 'POST':
        currency_status = request.POST.get('currency_status')
        minimum_withdraw = request.POST.get('minimum_withdraw')
        title = request.POST.get('title')

        try:
            minimum_withdraw = float(minimum_withdraw)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_currencies")

        checkbox_value = currency_status == "on"

        Available_currency.objects.filter( uid = uid ).update( 
                title = title,
                is_active = checkbox_value,
                )

        messages.success(request, "Updaated Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")

@staff_member_required(login_url='error500')
def manager_refresh_currencies(request):

    if request.method == 'POST':
        coin_id = "bitcoin,litecoin,bitcoin-cash,binancecoin,ripple,ethereum,solana,dogecoin,tron,matic-network,feyorra,dash"

        get_crypto_price(coin_id)

    return redirect("manager_currencies")

@staff_member_required(login_url='error500')
def manager_add_currencies(request):

    if request.method == 'POST':
        coin_id = "bitcoin,litecoin,bitcoin-cash,binancecoin,ripple,ethereum,solana,dogecoin,tron,matic-network,feyorra,dash"

        get_crypto_price(coin_id)

        return redirect("manager_currencies")
    return render(request , "manager/add_currencies.html")

@staff_member_required(login_url='error500')
def manager_delete_currencies(request, uid):

    if request.method == 'POST':
        coin_id = "bitcoin,litecoin,bitcoin-cash,binancecoin,ripple,ethereum,solana,dogecoin,tron,matic-network,feyorra,dash"

        get_crypto_price(coin_id)

    return redirect("manager_currencies")