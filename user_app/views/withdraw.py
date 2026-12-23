from django.shortcuts import render , redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Ads_code, Setting
from manager_app.models import Available_currency, Payment_request
from home.forms import CaptchaVerify
from manager_app.coingecko import get_crypto_price
from user_app.views.views_common_functions import convert_userdata_in_MK
from datetime import date, datetime, timedelta


@login_required(login_url='login')
def withdraw(request):

    # Getting User data from database
    profile = Profile.objects.get(user = request.user)
    get_user_balance = profile.balance
    balance = convert_userdata_in_MK(get_user_balance)

    currencies = Available_currency.objects.filter(is_active = True)


        # Getting Ad-Codes and setting
    withdraw_top_setting = Ads_code.objects.get( code_tag = "withdraw_top" )
    minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )

        # Ads-Codes and setting
    withdraw_top = withdraw_top_setting.ads_code
    minimum_withdraw = float(minimum_withdraw_amount_setting.setting_value)


    context = {
        'balance' :balance,
        'currencies' :currencies,
        "withdraw_top" : withdraw_top,
        "minimum_withdraw" : minimum_withdraw,
    }

    return render(request , "user/withdraw_options.html" ,  context)




@login_required(login_url='login')
def withdraw_request(request, key):

    # Getting User data from database
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    get_user_balance = profile.balance
    balance = convert_userdata_in_MK(get_user_balance)

    currencies = Available_currency.objects.filter(is_active = True).values("currency_code")
    currencies_dict = dict(enumerate(currencies))
    try:
        currencies_list = []
        for id in currencies_dict:
            for uid in currencies_dict[id]:
                currencies_list.append(currencies_dict[id][uid])
    except Exception as e:
        currencies_list = []

    # Checking for available currency 
    if key in currencies_list:

        if request.method == 'POST':
            amount = request.POST.get('amount')
            payment_method = request.POST.get('payment_method')
            captcha = CaptchaVerify(request.POST)
            profile = Profile.objects.get(user = request.user)
            balance = profile.balance
            balancex = convert_userdata_in_MK(get_user_balance)
            profile_lock_until = profile.profile_lock_until
            faucetpay_account = profile.faucetpay_email
            cwallet_account = profile.cwallet_id
            address =  ""
            time_now = datetime.now()


            try:
                amount = float(amount)
            except Exception:
                messages.warning(request, "Please enter a valid amount.")
                return redirect("withdraw")
            
            if 0 > amount:
                lock_profile_faucet_setting = Setting.objects.get( setting_name = "lock_profile_faucet" )
                lock_profile_faucet = int(lock_profile_faucet_setting.setting_value)
                future_time = time_now + timedelta(hours=lock_profile_faucet) 
                Profile.objects.filter( uid = user_uid ).update(  

                    profile_lock_until = future_time,
                )
                messages.warning(request, f"Enter a valid number. Your Account is locked for {lock_profile_faucet} hours. Negative number is not allowed and it could ban your account.")
                return redirect("withdraw")

            if amount > balance:
                messages.warning(request, f"Not enough balance. Your have only {balancex} tokens. Please earn tokens first.")
                return redirect("withdraw")

            if not captcha.is_valid():
                messages.error(request, "Captcha Failed.")
                return redirect("withdraw")

            profile_locked = profile_lock_until - time_now
            total_seconds = profile_locked.total_seconds()

            if total_seconds > 0:
                hours = int(total_seconds / 3600)
                minutes = int((total_seconds % 3600) / 60)
                messages.warning(request, f"Your Account is locked for {hours} Hours {minutes} Minutes.")
                return redirect("withdraw")           
            
            if payment_method == "":
                messages.warning(request, "Please select a Payment Method.")
                return redirect("withdraw")

            if payment_method == "faucetpay":
                if faucetpay_account == None:
                    messages.warning(request, "Please Update your FaucetPay E-mail Address.")
                    return redirect("withdraw")
                address = faucetpay_account

            if payment_method == "cwallet":
                if cwallet_account == None:
                    messages.warning(request, "Please Update your Cwallet ID.")
                    return redirect("withdraw")
                address = cwallet_account
            
            
                # Getting user account access
            username = profile.user
            user_uid = profile.uid
            selected_currency = Available_currency.objects.get(currency_code = key)
            currency = selected_currency.currency
            token_to_currency = selected_currency.token_to_currency
            token_to_currency = round( token_to_currency , 11)
            crypto_amount = amount * token_to_currency

            minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )
            minimum_withdraw = float(minimum_withdraw_amount_setting.setting_value)

            if minimum_withdraw > amount:
                messages.warning(request, f"Minimum withdraw amount is {minimum_withdraw} Tokens for {currency}")
                return redirect("withdraw")
            
            if profile.is_account_banned:
                messages.warning(request, "You cannot withdraw. Because, your account is banned. Contact with admin.")
                return redirect("withdraw")
            
            get_crypto_price()

            updated_balance = balance - amount
            
            # Updating User Account

            Profile.objects.filter( user = request.user ).update(
                        balance = updated_balance
                    )

            #Create new withdraw request
            create_new_request = Payment_request( 
                username = username,
                user_uid = user_uid,
                address = address,
                currency_code = key,
                currency = currency,
                token_amount = amount,
                amount = float(crypto_amount),
                payment_method = payment_method,
                )
            create_new_request.save()
            messages.success(request, "Withdraw request sent successfully.")
            return redirect("withdraw")
        
        # Handling withdraw request page 
        captcha_field = CaptchaVerify()
        s_currency = Available_currency.objects.get(currency_code = key)


            # Getting Ad-Codes and setting
        withdraw_top_setting = Ads_code.objects.get( code_tag = "withdraw_top" )
        withdraw_before_captcha_setting = Ads_code.objects.get( code_tag = "withdraw_before_captcha" )
        minimum_withdraw_amount_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )

            # Ads-Codes and setting
        withdraw_top = withdraw_top_setting.ads_code
        withdraw_before_captcha = withdraw_before_captcha_setting.ads_code
        minimum_withdraw = float(minimum_withdraw_amount_setting.setting_value)


        context = {
            'balance' : balance,
            'captcha' : captcha_field,
            'currency' : s_currency,
            "withdraw_top" : withdraw_top,
            "minimum_withdraw" : minimum_withdraw,
            "withdraw_before_captcha" : withdraw_before_captcha,
            "key" : key,
        }

        return render(request , "user/withdraw.html" ,  context)

    else:
        messages.warning(request, f"The currency, {key}, is not available at this moment. Please use another currency.")
        return redirect("withdraw")