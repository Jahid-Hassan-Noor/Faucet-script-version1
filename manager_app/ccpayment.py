import json
import time
import hmac
import hashlib
import binascii
import requests
from home.models import Setting, Withdrawal
from notifications.models import Notification
from home.models import Profile

def ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, user_uid, token_amount, token_id):
    
    amount = amount
    exact_amount = "{:.11f}".format(amount)
    ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )
    ccpayment_app_id = ccpayment_app_id_setting.setting_value
    app_id = ccpayment_app_id
    ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
    ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
    app_secret = ccpayment_app_secret
    url = "https://ccpayment.com/ccpayment/v2/applyAppWithdrawToCwallet"
    content = {
        "coinId": int(token_id),
        "cwalletUser": address,
        "orderId": str(int(time.time() * 1000)),
        "amount": exact_amount
    }

    timestamp = int(time.time())
    body = json.dumps(content)
    sign_text = f"{app_id}{timestamp}"
    if len(body) != 2:
        sign_text = f"{sign_text}{body}"
    else:
        body = ""

    h = hmac.new(app_secret.encode('utf-8'), sign_text.encode('utf-8'), hashlib.sha256)
    server_sign = binascii.hexlify(h.digest()).decode('utf-8')

    res = requests.post(url=url,
    headers={
        "Content-Type": "application/json;charset=uf8",
        "Appid": app_id,
        "Sign": server_sign,
        "Timestamp": f"{timestamp}"},
    data=body)

    result = res.json()
    result_status = result['code']
    profile = Profile.objects.get(uid = user_uid)
    balance = profile.balance
    restored_balance = balance + token_amount
    sender_setting = Setting.objects.get( setting_name = "website_name" )
    sender = sender_setting.setting_value
    total_paid_setting = Setting.objects.get( setting_name = "total_paid" )
    total_paid = float(total_paid_setting.setting_value)
    payment_in_dollar = round((amount * currency_to_dollar), 8)
    updated_total_paid = total_paid + payment_in_dollar

    if result_status == 10000:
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
            message = f"<p>Your payment has been <strong>Successful</strong>. Transiction ID - <strong>{transiction_id}</strong>, Amount - <strong>{exact_amount} {currency}</strong>.</p>",
            )
        create_new_notification.save()

    elif result_status == 14005:
        result_reason = result['reason']
                # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(
                    balance = restored_balance
                )

        #Create new notification
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Payment Failed.",
            message = f"<p>Your payment has been <strong>Failed</strong>. {result_reason}. Withdrawal amount is less than the minimum withdrawal limit of <strong>CWallet</strong>. Please gain some more tokens and try again.</p>",
            )
        create_new_notification.save()

    else:
        # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(
                    balance = restored_balance
                )

        #Create new notification
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Payment Failed.",
            message = "<p>Your payment has been <strong> Failed</strong>. Something went wrong, contact with admin.</p>",
            )
        create_new_notification.save()

