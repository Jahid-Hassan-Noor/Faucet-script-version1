from manager_app.models import *
from home.models import Profile
from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from user_app.models import Wallet

# from user_app.coingecko import get_crypto_price


@login_required(login_url='login')
def coin_swap(request):
    wallet = Wallet.objects.get(user = request.user)
    currencies = Available_currency.objects.filter(is_active = True).values("currency_code")
    currencies_dict = dict(enumerate(currencies))

    currencies = [inner_dict['currency_code'] for inner_dict in currencies_dict.values()]

    values = []
    for c in currencies:
        values.append(getattr(wallet, c))

    dictionary = {}
    for i in range(len(currencies)):
        dictionary[currencies[i]] = values[i]

    context = {
        "wallet": dictionary,
    }

    return render(request , "user/coin_swap.html" , context)



@login_required(login_url='login')
def user_add_currencies(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        currency = request.POST.get('currency')
        currency_code = request.POST.get('currency_code')
        coingecko_id = request.POST.get('coingecko_id')
        minimum_withdraw = request.POST.get('minimum_withdraw')

        #Create new withdrawal history
        add_currency = Available_currency( 
            title = title,
            currency = currency,
            currency_code = currency_code,
            coingecko_id = coingecko_id,
            minimum_withdraw = minimum_withdraw
        )
        add_currency.save()
        messages.success(request, "Added Successfully.")
        return redirect("user_currencies")

    return render(request , "user/add_currencies.html")



@login_required(login_url='login')
def user_update_currencies(request, uid):

    if request.method == 'POST':
        currency_status = request.POST.get('currency_status')
        title = request.POST.get('title')
        minimum_withdraw = request.POST.get('minimum_withdraw')

        try:
            minimum_withdraw = float(minimum_withdraw)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("user_currencies")

        checkbox_value = currency_status == "on"

        Available_currency.objects.filter( uid = uid ).update( 
                is_active = checkbox_value,
                title = title,
                minimum_withdraw = minimum_withdraw,
                )

        messages.success(request, "Updaated Successfully.")
        return redirect("user_currencies")
    return redirect("user_currencies")



@login_required(login_url='login')
def user_delete_currencies(request, uid):

    currency = Available_currency.objects.get(pk = uid)
    currency.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("user_currencies")



# @login_required(login_url='login')
# def user_refresh_currencies(request):

#     if request.method == 'POST':

#         return_result = get_crypto_price()
#         messages.success(request, return_result)
#         return redirect("user_currencies")

#     return redirect("user_currencies")