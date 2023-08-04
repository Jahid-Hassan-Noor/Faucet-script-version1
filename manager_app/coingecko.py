import requests
from manager_app.models import Available_currency
from home.models import Setting


def get_crypto_price():

    token_to_dollar_setting = Setting.objects.get( setting_name = "token_to_dollar" )
    token_to_dollar = float(token_to_dollar_setting.setting_value)
    dollar_to_token = 1/token_to_dollar
    available_currencies = Available_currency.objects.filter(is_active = True)

    currencies = Available_currency.objects.filter(is_active = True).values("coingecko_id")
    currencies_dict = dict(enumerate(currencies))

    coingecko_ids = [inner_dict['coingecko_id'] for inner_dict in currencies_dict.values()]
    coin_id = ",".join(coingecko_ids)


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

        for coin in available_currencies:
            currency_code = coin.currency_code
            coingecko_id = coin.coingecko_id

            currency_to_dollar = data[coingecko_id]['usd']
            token_to_currency = round((1/(currency_to_dollar * dollar_to_token)), 10)
            token_to_currency = "{:.10f}".format(token_to_currency)

            print(token_to_currency)

            Available_currency.objects.filter( currency_code = currency_code ).update(
                currency_to_dollar = currency_to_dollar,
                token_to_currency = token_to_currency
            )

        return "Updated Successfully."
    else:
        return "Something went wrong."