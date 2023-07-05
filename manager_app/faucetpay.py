import requests
from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from home.models import *
# from user_app.models import *



def faucetpay_payment( address, amount, currency):

    # api_key = 'YOUR_FAUCETPAY_API_KEY'
    api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
    api_key = api_key_setting.setting_value

    payload = {
        'api_key': api_key,
        'amount': amount,
        'to': address,
        'currency': currency
    }
    print("HI")
    print(payload)
    url = 'https://faucetpay.io/api/v1/send'

    response = requests.post(url, data=payload)
    result = response.json()

    if response.status_code == 200 and result['success']:
        # Payment successful, process accordingly
        # messages.success(request, "Payment Successful.")
        return redirect("dashboard")
    
    # Payment failed, handle error
    error_message = result.get('error_message', 'Payment failed')
    # return render(request, 'user/withdraw.html', {'error_message': error_message})
    return redirect("profile")

    # Render the payment form
    # return render(request, 'user/withdraw.html')


