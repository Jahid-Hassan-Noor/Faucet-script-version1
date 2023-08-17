from django.shortcuts import render , redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Ads_code
from user_app.models import Wallet
from manager_app.models import Available_currency, Payment_request
from home.forms import CaptchaVerify


@login_required(login_url='login')
def withdraw_page1(request):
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

    
    return render(request , "user/withdraw_page1.html" , context)






@login_required(login_url='login')
def withdraw_page2(request, key):
    captcha_field = CaptchaVerify()
    currency_details = Available_currency.objects.get( currency_code = key )
    wallet = Wallet.objects.get(user = request.user)
    currency_balance = getattr(wallet, key)


            # Getting Ad-Codes
    withdraw_top_setting = Ads_code.objects.get( code_tag = "withdraw_top" )
    withdraw_before_captcha_setting = Ads_code.objects.get( code_tag = "withdraw_before_captcha" )
          
        # Ads-Codes 
    withdraw_top = withdraw_top_setting.ads_code
    withdraw_before_captcha = withdraw_before_captcha_setting.ads_code



    context = {
        'captcha' : captcha_field,
        'currency_details' :currency_details,
        'currency_balance' :currency_balance,
        "withdraw_top" : withdraw_top,
        "withdraw_before_captcha" : withdraw_before_captcha,
    }

    return render(request , "user/withdraw_page2.html" ,  context)




@login_required(login_url='login')
def withdraw_request(request):

    if request.method == 'POST':
        amount = request.POST.get('amount')
        payment_method = request.POST.get('payment_method')
        currency_code = request.POST.get('currency_code')
        captcha = CaptchaVerify(request.POST)
        profile = Profile.objects.get(user = request.user)
        faucetpay_account = profile.faucetpay_email
        cwallet_account = profile.cwallet_email
        address =  ""
        key = currency_code
        
        if payment_method == "":
            messages.warning(request, "Please select a Payment Method.")
            return redirect("withdraw_page2" , key = key)

        if payment_method == "faucetpay":
            if faucetpay_account == None:
                messages.warning(request, "Please Update your FaucetPay E-mail Address.")
                return redirect("withdraw_page2" , key = key)
            address = faucetpay_account

        if payment_method == "cwallet":
            if cwallet_account == None:
                messages.warning(request, "Please Update your Cwallet E-mail Address.")
                return redirect("withdraw_page2" , key = key)
            address = cwallet_account
        
        else:

            messages.warning(request, "Currently the only payment method is FaucetPay.")
            return redirect("withdraw_page2" , key = key)
        
        if not captcha.is_valid():
            messages.error(request, "Captcha Failed.")
            return redirect("withdraw_page2" , key = key)
        
        try:
            amount = float(amount)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("withdraw_page2" , key = key)

            # Getting user account access
        username = profile.user
        user_uid = profile.uid
        wallet = Wallet.objects.get(user = request.user)
        wallet_uid = wallet.uid
        currency_balance = getattr(wallet, currency_code)
        selected_currency = Available_currency.objects.get(currency_code = currency_code)
        minimum_withdraw = selected_currency.minimum_withdraw

        if minimum_withdraw > float(amount):
            messages.warning(request, f"Minimum withdraw amount is {minimum_withdraw}.")
            return redirect("withdraw_page2" , key = key)
        
        if profile.is_account_banned:
            messages.warning(request, "You cannot withdraw. Because, your account is banned. Contact with admin.")
            return redirect("withdraw_page2" , key = key)
        

        updated_currency = currency_balance - amount
        updated_currency = "{:.11f}".format(updated_currency)
        update_fields = {currency_code : updated_currency}
        
        # Updating User Wallet
        Wallet.objects.filter( user = username ).update( **update_fields )
        #Create new withdraw request
        create_new_request = Payment_request( 
            username = username,
            user_uid = user_uid,
            wallet_uid = wallet_uid,
            address = address,
            currency_code = currency_code,
            amount = float(amount),
            payment_method = payment_method,
            )
        create_new_request.save()
        messages.success(request, "Withdraw request sent successfully.")
        return redirect("withdraw_page2" , key = key)

    return redirect("error500")
