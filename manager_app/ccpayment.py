import json
import hashlib
import time
import random
import requests
from django.http import JsonResponse
from home.models import Setting, Withdrawal
from user_app.models import Wallet
from notifications.models import Notification

def ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, wallet_uid, token_id):
    address = address
    amount = amount
    token_id = token_id
    timestamp = str(int(time.time()))
    print(timestamp)

    # amountForCWallet = "{:.8f}".format(amount / 100000000)

    ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )
    ccpayment_app_id = ccpayment_app_id_setting.setting_value
    appId = ccpayment_app_id
    ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
    ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
    appSecret = ccpayment_app_secret
    
    payload = {
        "token_id": token_id,
        "address": address,
        "merchant_order_id": timestamp + str(random.randint(1000, 9999)),
        "value": amount,
    }

    json_payload = json.dumps(payload)
    
    sign = hashlib.sha256((appId + appSecret + timestamp + json_payload).encode()).hexdigest()
    url = "https://admin.ccpayment.com/ccpayment/v1/withdraw"

    headers = {
        "Content-Type": "application/json",
        "Appid": appId,
        "Timestamp": timestamp,
        "Sign": sign,
    }

    response = requests.post(
        url,
        headers=headers,
        data=json_payload
    )
    result = response.json()
    print(result)
    result_status = result['status']
    result_message = result['message']
    user_wallet = Wallet.objects.get(uid = wallet_uid)
    currency_balance = getattr(user_wallet, currency_code)
    restored_balance = float(currency_balance) + amount
    updated_currency = "{:.11f}".format(restored_balance)
    update_fields = {currency_code : updated_currency}
    sender_setting = Setting.objects.get( setting_name = "website_name" )
    sender = sender_setting.setting_value
    total_paid_setting = Setting.objects.get( setting_name = "total_paid" )
    total_paid = float(total_paid_setting.setting_value)
    payment_in_dollar = round((amount * currency_to_dollar), 8)
    updated_total_paid = total_paid + payment_in_dollar

    if result_status == 200:
        #Create new withdrawal history
        create_new_withdrawal = Withdrawal( 
            username = username,
            currency = currency,
            currency_code = currency_code,
            amount = amount,
            transiction_id = transiction_id,
        )
        create_new_withdrawal.save()

        Setting.objects.filter( setting_name = "total_paid" ).update(
                setting_value = updated_total_paid
            )

        #Create new Withdraw log
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Payment Successful.",
            message = f"<p>Your payment has been <strong>Successful</strong>. Transiction ID - <strong>{transiction_id}</strong>, Amount - <strong>{amount} {currency}</strong>.</p>",
            )
        create_new_notification.save()


    elif result_status in [456, 301]:
        # Updating User Account
        Wallet.objects.filter( uid = wallet_uid ).update(
            **update_fields
        )

        #Create new notification
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Payment Failed.",
            message = f"<p>Your payment has <strong>Failed</strong>. Because, {result_message} Your balance has been restored.</p>",
            )
        create_new_notification.save()

    else:
        # Updating User Account
        Wallet.objects.filter( uid = wallet_uid ).update(
            **update_fields
        )

        #Create new notification
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Payment Failed.",
            message = "Your payment has been <strong>Failed</strong>. Something went wrong, contact with admin.",
            )
        create_new_notification.save()
    return JsonResponse(response.json())

    # return JsonResponse({"error": "Invalid request method"})
