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


                    # PTC Options handler

@staff_member_required(login_url='error500')
def manager_update_currencies(request, uid):

    if request.method == 'POST':
        currency_status = request.POST.get('currency_status')
        title = request.POST.get('title')

        checkbox_value = currency_status == "on"

        Available_currency.objects.filter( uid = uid ).update( 
                title = title,
                is_active = checkbox_value,
                )

        messages.success(request, "Updaated Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")

@staff_member_required(login_url='error500')
def manager_refresh_currencies(request):

    if request.method == 'POST':
        coid_id = {}
        messages.success(request, "Updaated Successfully.")
        return redirect("manager_currencies")
    return redirect("manager_currencies")