import requests
from manager_app.models import *
from home.models import Setting


def get_crypto_price(coin_id):

    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )
    token_to_dollar = float(token_to_dollar_setting.setting_value)
    dollar_to_token = 1/token_to_dollar

    url = f"https://api.coingecko.com/api/v3/simple/price"
    currency = 'usd'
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

        # Bitcoin Price Update
        btc_to_dollar = data['bitcoin']['usd']
        token_to_btc = round((1/(btc_to_dollar * dollar_to_token)), 10)
        token_to_btc = "{:.10f}".format(token_to_btc)

        print(token_to_btc)

        Available_currency.objects.filter( currency_code = "btc" ).update(
            currency_to_dollar = btc_to_dollar,
            token_to_currency = token_to_btc
        )

        # Litecoin Price Update
        ltc_to_dollar = data['litecoin']['usd']
        token_to_ltc = round((1/(ltc_to_dollar * dollar_to_token)), 10)
        token_to_ltc = "{:.10f}".format(token_to_ltc)

        print(token_to_ltc)















        

        # Available_currency.objects.filter( currency_code = "ltc" ).update(
        #     currency_to_dollar = ltc_to_dollar,
        #     token_to_currency = token_to_ltc
        # )

        # # Bitcoin-cash Price Update
        # bch_to_dollar = data['bitcoin-cash']['usd']
        # token_to_bch = round((1/(bch_to_dollar * dollar_to_token)), 10)
        # token_to_bch = "{:.10f}".format(token_to_bch)

        # print(token_to_bch)

        # Available_currency.objects.filter( currency_code = "bch" ).update(
        #     currency_to_dollar = bch_to_dollar,
        #     token_to_currency = token_to_bch
        # )

        # # Binanace Coin Price Update
        # bnb_to_dollar = data['binancecoin']['usd']
        # token_to_bnb = round((1/(bnb_to_dollar * dollar_to_token)), 10)
        # token_to_bnb = "{:.10f}".format(token_to_bnb)

        # print(token_to_bnb)

        # Available_currency.objects.filter( currency_code = "bnb" ).update(
        #     currency_to_dollar = bnb_to_dollar,
        #     token_to_currency = token_to_bnb
        # )

        # # Ripple Price Update
        # xrp_to_dollar = data['ripple']['usd']
        # token_to_xrp = round((1/(xrp_to_dollar * dollar_to_token)), 10)
        # token_to_xrp = "{:.10f}".format(token_to_xrp)

        # print(token_to_xrp)

        # Available_currency.objects.filter( currency_code = "xrp" ).update(
        #     currency_to_dollar = xrp_to_dollar,
        #     token_to_currency = token_to_xrp
        # )

        # # Ethereum Price Update
        # eth_to_dollar = data['ethereum']['usd']
        # token_to_eth = round((1/(eth_to_dollar * dollar_to_token)), 10)
        # token_to_eth = "{:.10f}".format(token_to_eth)

        # print(token_to_eth)

        # Available_currency.objects.filter( currency_code = "eth" ).update(
        #     currency_to_dollar = eth_to_dollar,
        #     token_to_currency = token_to_eth
        # )

        # # Solana Price Update
        # sol_to_dollar = data['solana']['usd']
        # token_to_sol = round((1/(sol_to_dollar * dollar_to_token)), 10)
        # token_to_sol = "{:.10f}".format(token_to_sol)

        # print(token_to_sol)

        # Available_currency.objects.filter( currency_code = "sol" ).update(
        #     currency_to_dollar = sol_to_dollar,
        #     token_to_currency = token_to_sol
        # )

        # # Dogecoin Price Update
        # doge_to_dollar = data['dogecoin']['usd']
        # token_to_doge = round((1/(doge_to_dollar * dollar_to_token)), 10)
        # token_to_doge = "{:.10f}".format(token_to_doge)

        # print(token_to_doge)

        # Available_currency.objects.filter( currency_code = "doge" ).update(
        #     currency_to_dollar = doge_to_dollar,
        #     token_to_currency = token_to_doge
        # )

        # # Tron Price Update
        # trx_to_dollar = data['tron']['usd']
        # token_to_trx = round((1/(trx_to_dollar * dollar_to_token)), 10)
        # token_to_trx = "{:.10f}".format(token_to_trx)

        # print(token_to_trx)

        # Available_currency.objects.filter( currency_code = "trx" ).update(
        #     currency_to_dollar = trx_to_dollar,
        #     token_to_currency = token_to_trx
        # )

        # # Polygon Price Update
        # matic_to_dollar = data['matic-network']['usd']
        # token_to_matic = round((1/(matic_to_dollar * dollar_to_token)), 10)
        # token_to_matic = "{:.10f}".format(token_to_matic)

        # print(token_to_matic)

        # Available_currency.objects.filter( currency_code = "matic" ).update(
        #     currency_to_dollar = matic_to_dollar,
        #     token_to_currency = token_to_matic
        # )

        # # Feyorra Price Update
        # fey_to_dollar = data['feyorra']['usd']
        # token_to_fey = round((1/(fey_to_dollar * dollar_to_token)), 10)
        # token_to_fey = "{:.10f}".format(token_to_fey)

        # print(token_to_matic)

        # Available_currency.objects.filter( currency_code = "fey" ).update(
        #     currency_to_dollar = fey_to_dollar,
        #     token_to_currency = token_to_fey
        # )
        # dash = 'dash'
        # # Dash Price Update
        # dash_to_dollar = data[dash]['usd']
        # dash = round((1/(dash_to_dollar * dollar_to_token)), 10)
        # dash = "{:.10f}".format(dash)

        # print(token_to_matic)

        # Available_currency.objects.filter( currency_code = "dash" ).update(
        #     currency_to_dollar = dash_to_dollar,
        #     token_to_currency = dash
        # )

        return "Updated Successfully."
    else:
        return "Something went wrong."