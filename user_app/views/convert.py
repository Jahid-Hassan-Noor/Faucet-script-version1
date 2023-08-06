from home.models import Profile
from user_app.models import Wallet
from manager_app.models import Available_currency
from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages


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
        token_to_currency = round( token_to_currency , 10)

        if amount > token_balance:

            messages.success(request, "Not enough tokens.")
            return redirect("convert")
        
        if currency == "":

            messages.warning(request, "Please select a currency.")
            return redirect("convert")

        crypto_amount = amount * token_to_currency
        updated_balance = token_balance - amount
        updated_currency = currency_balance + crypto_amount
        updated_currency = "{:.11f}".format(updated_currency)
        update_fields = {currency : updated_currency}
        crypto_amount = "{:.11f}".format(crypto_amount)
        print(token_to_currency)
        print(crypto_amount)
        print(amount)
        print(currency_balance)
        print(updated_currency)


        Profile.objects.filter( user = request.user ).update(
                    balance = updated_balance
                )

        Wallet.objects.filter( user = request.user ).update(
                    **update_fields
                )
        messages.success(request, f"Convertion Successfull.")
        return redirect("convert")

    
    return render(request , "user/convert.html" , context)


