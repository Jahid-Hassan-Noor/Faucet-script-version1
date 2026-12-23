from manager_app.models import Available_currency
from django.shortcuts import render, redirect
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



@staff_member_required(login_url='error500')
def manager_add_currencies(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        currency = request.POST.get('currency')
        currency_code = request.POST.get('currency_code')
        coingecko_id = request.POST.get('coingecko_id')
        ccpayment_token_id = request.POST.get('ccpayment_token_id')
        faucetpay = request.POST.get('faucetpay')
        cwallet = request.POST.get('cwallet')

        faucetpay_value = faucetpay == "on"
        cwallet_value = cwallet == "on"

        #Create new withdrawal history
        add_currency = Available_currency( 
            title = title,
            currency = currency,
            currency_code = currency_code,
            coingecko_id = coingecko_id,
            ccpayment_token_id = ccpayment_token_id,
            faucetpay = faucetpay_value,
            cwallet = cwallet_value,
        )
        add_currency.save()
        messages.success(request, "Added Successfully.")
        return redirect("manager_currencies")

    return render(request , "manager/add_currencies.html")



@staff_member_required(login_url='error500')
def manager_update_currencies(request, uid):

    if request.method == 'POST':
        currency_status = request.POST.get('currency_status')
        title = request.POST.get('title')
        faucetpay = request.POST.get('faucetpay')
        cwallet = request.POST.get('cwallet')

        checkbox_value = currency_status == "on"
        faucetpay_value = faucetpay == "on"
        cwallet_value = cwallet == "on"

        Available_currency.objects.filter( uid = uid ).update( 
                is_active = checkbox_value,
                title = title,
                faucetpay = faucetpay_value,
                cwallet = cwallet_value,
            )

        messages.success(request, "Updaated Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")



@staff_member_required(login_url='error500')
def manager_delete_currencies(request, uid):

    currency = Available_currency.objects.get(pk = uid)
    currency.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_currencies")



@staff_member_required(login_url='error500')
def manager_refresh_currencies(request):

    if request.method == 'POST':

        return_result = get_crypto_price()
        messages.success(request, return_result)
        return redirect("manager_currencies")

    return redirect("manager_currencies")