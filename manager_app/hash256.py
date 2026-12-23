import json
import time
import hmac
import hashlib
import binascii

# def ccpayment(address, amount, currency, currency_code, currency_to_dollar, username, transiction_id, user_uid, token_amount, token_id):
    
#     amount = amount
#     exact_amount = "{:.11f}".format(amount)
#     ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )
#     ccpayment_app_id = ccpayment_app_id_setting.setting_value
#     app_id = ccpayment_app_id
#     ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
#     ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
#     app_secret = ccpayment_app_secret
#     url = "https://ccpayment.com/ccpayment/v2/applyAppWithdrawToCwallet"
#     content = {
#         "coinId": int(token_id),
#         "cwalletUser": address,
#         "orderId": str(int(time.time() * 1000)),
#         "amount": exact_amount
#     }

#     timestamp = int(time.time())
#     body = json.dumps(content)
#     sign_text = f"{app_id}{timestamp}"
#     if len(body) != 2:
#         sign_text = f"{sign_text}{body}"
#     else:
#         body = ""

#     h = hmac.new(app_secret.encode('utf-8'), sign_text.encode('utf-8'), hashlib.sha256)
#     server_sign = binascii.hexlify(h.digest()).decode('utf-8')



name = "Adinda"
key = "sister"
h = hmac.new(key.encode('utf-8'), name.encode('utf-8'), hashlib.sha256)
hashed_name = binascii.hexlify(h.digest()).decode('utf-8')
print(hashed_name)