from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from home.models import Withdrawal
from manager_app.models import Payment_request, Available_currency
from django.core.paginator import Paginator
from manager_app.faucetpay import faucetpay_payment
from manager_app.ccpayment import ccpayment


@staff_member_required(login_url='error500')
def manager_withdrawals(request):
    all_withdrawals = Withdrawal.objects.all().order_by('withdraw_time')[::-1]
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
        payment_method = withdraw_request.payment_method
        token_amount = withdraw_request.token_amount
        amount = float(withdraw_request.amount)
        selected_currency = Available_currency.objects.get(currency_code = currency_code)
        currency = selected_currency.currency
        currency_to_dollar = selected_currency.currency_to_dollar
        token_id = selected_currency.ccpayment_token_id
        if payment_method == "faucetpay":
            faucetpay_payment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, token_amount, user_uid)
        if payment_method == "cwallet":
            ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, user_uid, token_amount, token_id)
        withdraw_request.delete()
        messages.success(request, "Withdrawal Request Confirmed.")
        return redirect("manager_withdraw_requests")

    return redirect("error500")