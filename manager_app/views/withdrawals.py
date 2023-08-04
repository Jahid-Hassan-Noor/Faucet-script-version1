from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
# from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import Withdrawal
# from user_app.models import *
from manager_app.models import Payment_request, Available_currency
# from user_app.views.views_common_functions import 
from django.core.paginator import Paginator
from manager_app.faucetpay import faucetpay_payment


@staff_member_required(login_url='error500')
def manager_withdrawals(request):
    all_withdrawals = Withdrawal.objects.all().order_by('withdraw_time')
    paginator = Paginator(all_withdrawals, 50)
    page_number = request.GET.get('page')
    withdrawals = paginator.get_page(page_number)
    context = { 
        'withdrawals': withdrawals,
        }
    
    return render(request , "manager/withdrawals.html" , context)


@staff_member_required(login_url='error500')
def manager_withdraw_requests(request):
    all_requests = Payment_request.objects.all().order_by('request_time')
    paginator = Paginator(all_requests, 50)
    page_number = request.GET.get('page')
    requests = paginator.get_page(page_number)
    context = { 
        'requests': requests,
        }
    
    return render(request , "manager/withdraw_requests.html" , context)


@staff_member_required(login_url='error500')
def manager_confirm_payment(request , uid):
    if request.method == 'POST':
        withdraw_request = Payment_request.objects.get( pk = uid )
        username = withdraw_request.username
        user_uid = withdraw_request.user_uid
        address = withdraw_request.address
        currency = withdraw_request.currency
        currency_code = withdraw_request.currency_code
        transiction_id = withdraw_request.uid
        selected_currency = Available_currency.objects.get(currency = currency)
        satoshi_to_token = selected_currency.satoshi_to_token
        amount = float(withdraw_request.amount) / satoshi_to_token
        faucetpay_payment(address, amount, currency, currency_code, username, satoshi_to_token, transiction_id, user_uid)
        withdraw_request.delete()
        messages.success(request, "Withdrawal Request Confirmed.")
        return redirect("manager_withdraw_requests")

    return redirect("error500")