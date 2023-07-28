import requests
from home.models import *
from notifications.models import *



# def faucetpay_payment(address, amount, currency, currency_code, username, satoshi_to_coin, transiction_id, user_uid):

#     # api_key = 'YOUR_FAUCETPAY_API_KEY'
#     api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
#     api_key = api_key_setting.setting_value

#     payload = {
#         'api_key': api_key,
#         'amount': amount,
#         'to': address,
#         'currency': currency
#     }
#     url = 'https://faucetpay.io/api/v1/send'

#     response = requests.post(url, data=payload)
#     result = response.json()
#     result_status = result['status']
#     result_message = result['message']
#     unconverted_amount = amount * satoshi_to_coin
#     profile = Profile.objects.get(uid = user_uid)
#     user_balance = profile.balance
#     restored_balance = user_balance + unconverted_amount
#     sender_setting = Setting.objects.get( setting_name = "website_name" )
#     sender = sender_setting.setting_value

#     if result_status == 200:
#         #Create new withdrawal history
#         create_new_withdrawal = Withdrawal( 
#             username = username,
#             currency = currency,
#             currency_code = currency_code,
#             amount = unconverted_amount,
#             transiction_id = transiction_id,
#         )
#         create_new_withdrawal.save()

#         #Create new Withdraw log
#         create_new_notification = Notification( 
#             sender = sender,
#             username = username,
#             title = "Payment Successful.",
#             message = f"<p>Your payment has been <strong>Successful</strong>. Transiction ID - <strong>{transiction_id}</strong>, Amount - <strong>{unconverted_amount} coins</strong>.</p>",
#             )
#         create_new_notification.save()
#         print(f"{result_status} -- {result_message}")


#     elif result_status in [456, 301]:
#         # Updating User Account
#         Profile.objects.filter( uid = user_uid ).update( balance = restored_balance )

#         #Create new notification
#         create_new_notification = Notification( 
#             sender = sender,
#             username = username,
#             title = "Payment Failed.",
#             message = f"<p>Your payment has been <strong>Failed</strong>. Because, {result_message}</p>",
#             )
#         create_new_notification.save()

#     else:
#         # Updating User Account
#         Profile.objects.filter( uid = user_uid ).update( balance = restored_balance )

#         #Create new notification
#         create_new_notification = Notification( 
#             sender = sender,
#             username = username,
#             title = "Payment Failed.",
#             message = "Your payment has been <strong>Failed</strong>. Something went wrong, contact with admin.",
#             )
#         create_new_notification.save()




def get_crypto_price(coin_id, currency):
    url = f"https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coin_id,
        "vs_currencies": currency,
    }
    headers = {
        "Content-Type": "application/json",
    }

    response = requests.get(url, params=params, headers=headers)

    if response.status_code == 200:
        data = response.json()
        return data.get(coin_id, {}).get(currency)
    else:
        return None