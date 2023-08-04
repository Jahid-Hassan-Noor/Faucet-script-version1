from home.models import Profile
from user_app.models import Wallet
from manager_app.models import Available_currency
from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import F
# from user_app.coingecko import get_crypto_price


@login_required(login_url='login')
def convert(request):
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

    if request.method == 'POST':
        amount = request.POST.get('amount')
        currency = request.POST.get('currency')

        
        try:
            amount = float(amount)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("convert")

        profile = Profile.objects.get(user = request.user)
        wallet = Wallet.objects.get(user = request.user)
        selected_currency = Available_currency.objects.get(currency_code = currency)
        token_balance = profile.balance
        currency_balance = getattr(wallet, currency)
        token_to_currency = selected_currency.token_to_currency

        if amount > token_balance:

            messages.success(request, "Not enough tokens.")
            return redirect("convert")
        
        if currency == "":

            messages.warning(request, "Please select a currency.")
            return redirect("convert")

        crypto_amount = token_balance * token_to_currency
        print(token_to_currency)
        print(crypto_amount)
        print(currency_balance)
        updated_currency = currency_balance + crypto_amount
        # updated_currency = F(currency_balance) + crypto_amount
        update_fields = {currency : updated_currency}


        Wallet.objects.filter( user = request.user ).update(
                    **update_fields
                )
        # Wallet.objects.filter( user = request.user ).update(
        #             currency_balance = updated_currency
        #         )
        messages.success(request, f"Convertion Successfull.")
        return redirect("convert")



    
    return render(request , "user/convert.html" , context)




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

