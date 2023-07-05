from manager_app.models import *
# from manager_app.models import Allowed_currency
from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages


@staff_member_required(login_url='error500')
def manager_currencies(request):
    currencies = Available_currency.objects.all()


    context = {
        "currencies": currencies,
    }
    
    return render(request , "manager/currencies.html" , context)


@staff_member_required(login_url='error500')
def manager_delete_currency(request, uid):
    if request.method == 'POST':
        pi = Available_currency.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_currencies")
    return redirect("error500")


                    # PTC Options handler

@staff_member_required(login_url='error500')
def manager_add_currencies(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        currency_code = request.POST.get('currency_code')
        currency = request.POST.get('currency')
        satoshi_to_coin = request.POST.get('satoshi_to_coin')

        currency_check = Available_currency.objects.filter(currency_code = currency_code)

        if currency_check.exists():
            messages.error(request, "This currency is already added.")
            return redirect("manager_currencies")

        try:
            satoshi_to_coin = float(satoshi_to_coin)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_currencies")
        
        #Create the option
        add_currency = Available_currency( 
            title = title,
            currency_code = currency_code,
            currency = currency,
            satoshi_to_coin = satoshi_to_coin,
        )
        add_currency.save()

        messages.success(request, "Added Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")