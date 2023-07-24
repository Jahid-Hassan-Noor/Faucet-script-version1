from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from home.models import *
from manager_app.models import *
from home.forms import CaptchaVerify

@login_required(login_url='login')
def withdraw(request):
    # captcha_field = CaptchaVerify()
    available_currencies = Available_currency.objects.filter( is_active = True )

    context = {
        "available_currencies": available_currencies,
        # 'captcha' : captcha_field,
    }

    if request.method == 'POST':
        address = request.POST.get('address')
        amount = request.POST.get('amount')
        currency_code = request.POST.get('currency_code')
        # captcha = CaptchaVerify(request.POST)
        
        # if not captcha.is_valid():
        #     messages.error(request, "Captcha Failed.")
        #     return HttpResponseRedirect(request.path_info)

            # Getting user account access
        profile = Profile.objects.get(user = request.user)
        username = profile.user
        user_uid = profile.uid
        user_balance = profile.balance
        minimum_withdraw_setting = Setting.objects.get( setting_name = "minimum_withdraw_amount" )
        minimum_withdraw = float(minimum_withdraw_setting.setting_value)

        if currency_code == "":
            messages.warning(request, "Please select a Currency.")
            return HttpResponseRedirect(request.path_info)
        
        if minimum_withdraw > float(amount):
            messages.warning(request, f"Minimum withdraw amount is {minimum_withdraw} tokens.")
            return HttpResponseRedirect(request.path_info)
        
        if profile.is_account_banned:
            messages.warning(request, "You cannot withdraw. Because, your account is banned. Contact with admin.")
            return HttpResponseRedirect(request.path_info)
        
        selected_currency = Available_currency.objects.get(currency_code = currency_code)
        currency = selected_currency.currency
        updated_balance = user_balance - int(amount)
        
        # Updating User Account
        Profile.objects.filter( user = username ).update( balance = updated_balance )
        #Create new withdraw request
        create_new_request = Payment_request( 
            username = username,
            user_uid = user_uid,
            address = address,
            currency_code = currency_code,
            currency = currency,
            amount = float(amount),
            )
        create_new_request.save()
        messages.success(request, "Withdraw request sent successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/withdraw.html" ,  context)
