import requests
from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from home.models import *
from faucetpay.models import *

def faucetpay_payment(request):
    if request.method == 'POST':
        address = request.POST.get('address')
        amount = request.POST.get('amount')
        currency = request.POST.get('currency')

        # api_key = 'YOUR_FAUCETPAY_API_KEY'
        api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
        api_key = int(api_key_setting.setting_value)
        # currency = 'BTC'  # Replace with the desired currency

        payload = {
            'api_key': api_key,
            'amount': amount,
            'to': address,
            'currency': currency
        }
        print(payload)
        # url = 'https://faucetpay.io/api/v1/send'

        # response = requests.post(url, data=payload)
        # result = response.json()

        # if response.status_code == 200 and result['success']:
        #     # Payment successful, process accordingly
        #     return render(request, 'payment_success.html')
        
        # # Payment failed, handle error
        # error_message = result.get('error_message', 'Payment failed')
        # return render(request, 'payment_failure.html', {'error_message': error_message})

    # Render the payment form
    return render(request, 'user/withdraw.html')



@staff_member_required(login_url='error500')
def delete_currency(request, uid):
    if request.method == 'POST':
        pi = Currency.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_currencies")
    return redirect("error500")


                    # PTC Options handler

@staff_member_required(login_url='error500')
def add_currencies(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        shortform = request.POST.get('shortform')
        crypto_code = request.POST.get('crypto_code')

        currency_check = Currency.objects.filter(shortform = shortform)

        if currency_check.exists():
            messages.error(request, "This currency is already added.")
            return redirect("manager_currencies")
            
        #Create the option
        add_currency = Currency( 
            title = title,
            shortform = shortform,
            currency_code = crypto_code,
        )
        add_currency.save()

        messages.success(request, "Added Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")