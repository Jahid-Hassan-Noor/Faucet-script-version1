from manager_app.models import Available_currency
from home.models import Setting
from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from user_app.models import Wallet
from user_app.views.views_common_functions import commission_amount_function
from manager_app.coingecko import get_crypto_price


@login_required(login_url='login')
def coin_swap(request):
    wallet = Wallet.objects.get(user = request.user)
    currencies = Available_currency.objects.filter(is_active = True).values("currency_code")
    currencies_dict = dict(enumerate(currencies))
    coin_swap_commission_setting = Setting.objects.get( setting_name = "coin_swap_commission" )
    coin_swap_commission = coin_swap_commission_setting.setting_value



    currencies = [inner_dict['currency_code'] for inner_dict in currencies_dict.values()]

    values = []
    for c in currencies:
        values.append(getattr(wallet, c))

    dictionary = {}
    for i in range(len(currencies)):
        dictionary[currencies[i]] = values[i]

    context = {
        "wallet": dictionary,
        'coin_swap_commission' : coin_swap_commission,
    }


    
    if request.method == 'POST':
        amount = request.POST.get('amount')
        currency1 = request.POST.get('currency1')
        currency2 = request.POST.get('currency2')

        get_crypto_price()
        
        try:
            amount = float(amount)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("coin_swap")

        wallet = Wallet.objects.get(user = request.user)
        selected_currency1 = Available_currency.objects.get(currency_code = currency1)
        currency_balance1 = getattr(wallet, currency1)
        token_to_currency1 = selected_currency1.token_to_currency
        token_to_currency1 = round( token_to_currency1 , 11)

        selected_currency2 = Available_currency.objects.get(currency_code = currency2)
        currency_balance2 = getattr(wallet, currency2)
        token_to_currency2 = selected_currency2.token_to_currency
        token_to_currency2 = round( token_to_currency2 , 11)

        if amount > currency_balance1:

            messages.success(request, "Not enough tokens.")
            return redirect("coin_swap")
        
        if currency1 == "":

            messages.warning(request, "Please select a currency you want to swap.")
            return redirect("coin_swap")
        
        if currency2 == "":

            messages.warning(request, "Please select a currency you want to recieve.")
            return redirect("coin_swap")
        
        if currency1 == currency2:

            messages.warning(request, "You have selected the same currency both side.")
            return redirect("coin_swap")

        token_amount = amount / token_to_currency1
        updated_currency1 = currency_balance1 - amount
        updated_currency1 = round( updated_currency1 , 11)
        updated_currency1 = "{:.11f}".format(updated_currency1)
        
        crypto_amount = token_amount * token_to_currency2
        crypto_amount_tax = commission_amount_function(crypto_amount, float(coin_swap_commission))
        crypto_amount_after_tax = crypto_amount - crypto_amount_tax
        updated_currency2 = currency_balance2 + crypto_amount_after_tax
        updated_currency2 = round( updated_currency2 , 11)
        updated_currency2 = "{:.11f}".format(updated_currency2)

        update_fields = {currency1 : updated_currency1,
                         currency2 : updated_currency2}

        Wallet.objects.filter( user = request.user ).update(
                    **update_fields
                )
        messages.success(request, f"Coin Swaped Successfully.")
        return redirect("coin_swap")



    return render(request , "user/coin_swap.html" , context)



