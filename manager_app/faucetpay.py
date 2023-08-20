import requests
from home.models import Setting, Withdrawal
from user_app.models import Wallet
from notifications.models import Notification



def faucetpay_payment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, wallet_uid):

    # api_key = 'YOUR_FAUCETPAY_API_KEY'
    api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
    api_key = api_key_setting.setting_value
    satoshi_amount = float(amount * 100000000)
    exact_amount = "{:.11f}".format(amount)

    payload = {
        'api_key': api_key,
        'amount': satoshi_amount,
        'to': address,
        'currency': currency
    }
    url = 'https://faucetpay.io/api/v1/send'

    response = requests.post(url, data=payload)
    result = response.json()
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
            message = f"<p>Your payment has been <strong>Successful</strong>. Transiction ID - <strong>{transiction_id}</strong>, Amount - <strong>{exact_amount} {currency}</strong>.</p>",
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




