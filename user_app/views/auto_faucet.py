from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from user_app.models import Auto_faucet_history
from manager_app.models import Available_currency, Auto_faucet_boost, Auto_faucet_frequency
from home.models import Setting, Profile, Withdrawal
from manager_app.models import Feature
from notifications.models import Notification
from home.forms import CaptchaVerify
import requests
import uuid
import json
import hashlib
import time
import random
import requests
from user_app.views.views_common_functions import convert_userdata_in_MK, bonus_percent_function, commission_amount_function


@login_required(login_url='login')
def auto_faucet(request):
    
    captcha_field = CaptchaVerify()
    profile = Profile.objects.get(user = request.user)
    get_user_balance = profile.balance
    balance = convert_userdata_in_MK(get_user_balance)
    # Getting Settings 
    feature_auto_faucet = Feature.objects.get( feature_name = "auto_faucet" )

    # Converting Settings Value 
    currencies = Available_currency.objects.filter(is_active = True)
    frequencies = Auto_faucet_frequency.objects.all()
    boosts = Auto_faucet_boost.objects.all()


    context = {
        'feature_auto_faucet' : feature_auto_faucet,
        'balance' : balance,
        "currencies": currencies,
        'frequencies' : frequencies,
        'boosts' : boosts,
        'captcha' : captcha_field,
    }

    
    if request.method == 'POST':
        currency = request.POST.get('currency')
        payment_method = request.POST.get('payment_method')
        frequency = request.POST.get('frequencies')
        boost = request.POST.get('boosts')
        captcha = CaptchaVerify(request.POST)
        
        if payment_method == "":
            messages.warning(request, "Please select a Payment Method.")
            return HttpResponseRedirect(request.path_info)
        
        if currency == "":
            messages.warning(request, "Please select a Currency.")
            return HttpResponseRedirect(request.path_info)
        
        if frequency == "":
            messages.warning(request, "Please select a Frequency.")
            return HttpResponseRedirect(request.path_info)
        
        if boost == "":
            messages.warning(request, "Please select a Boost Option.")
            return HttpResponseRedirect(request.path_info)
        
        if payment_method == "faucetpay":
            faucetpay_available_currencies_setting = Setting.objects.get( setting_name = "faucetpay_available_currencies" )
            faucetpay_available_currencies = faucetpay_available_currencies_setting.setting_value
            faucetpay_available_currencies_list = faucetpay_available_currencies.split(", ")

            if currency not in faucetpay_available_currencies_list:
                messages.error(request, "This currency is not available in FaucetPay.")
                return HttpResponseRedirect(request.path_info)
        
        if payment_method == "cwallet":
            selected_currency = Available_currency.objects.get( currency_code = currency)
            ccpayment_token_check = selected_currency.ccpayment_token_id

            if ccpayment_token_check == "Not_Available_in_Cwallet":
                messages.error(request, "This currency is not available in Cwallet.")
                return HttpResponseRedirect(request.path_info)

        auto_faucet_token_cost_setting = Setting.objects.get( setting_name = "auto_faucet_token_cost" )
        auto_faucet_token_cost = float(auto_faucet_token_cost_setting.setting_value)
        token_cost_after_boost = auto_faucet_token_cost * float(boost)


        if not captcha.is_valid():
            messages.error(request, "Captcha Failed.")
            return HttpResponseRedirect(request.path_info)
                
        if token_cost_after_boost > get_user_balance:
            messages.error(request, f"You don't have enough tokens. Minimum {token_cost_after_boost} tokens are required.")
            return HttpResponseRedirect(request.path_info)

        key_list = [currency, payment_method, frequency, boost]
        key = "-".join(key_list)

        return redirect("auto_faucet_claim" , key = key)
    
    return render(request , "user/auto_faucet.html" , context)





# Auto-Faucet Claim Page Starts from here... 

@login_required(login_url='login')
def auto_faucet_claim(request, key):

    # Getting data
    data = key
    data_list = data.split("-")
    currency_code = data_list[0]
    payment_method = data_list[1]
    get_frequency = data_list[2]
    frequency = Auto_faucet_frequency.objects.get( time = get_frequency )
    frequencys = int(frequency.time)
    frequency_bonus = frequency.frequency_bonus
    get_boost = float(data_list[3])
    boost = Auto_faucet_boost.objects.get( boost = get_boost )
    boostx = boost.boost
    boost_charge = boost.boost_charge

    selected_currency = Available_currency.objects.get(currency_code = currency_code)
    token_to_currency = selected_currency.token_to_currency
    currency_upper = selected_currency.currency
    currency_to_dollar = selected_currency.currency_to_dollar
    token_id_from_model = selected_currency.ccpayment_token_id

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    token_balance = profile.balance
    user_uid = profile.uid
    user_energy = profile.energy
    user_level = profile.level
    user_exp = profile.exp
    faucetpay_account = profile.faucetpay_email
    cwallet_account = profile.cwallet_id
    address = ""
    

    # Getting Settings 
    feature_auto_faucet = Feature.objects.get( feature_name = "auto_faucet" )
    auto_faucet_token_cost_setting = Setting.objects.get( setting_name = "auto_faucet_token_cost" )
    auto_faucet_exp_setting = Setting.objects.get( setting_name = "auto_faucet_exp_reward" )
    auto_faucet_energy_setting = Setting.objects.get( setting_name = "auto_faucet_energy_reward" )

    # Converting Settings Value 
    auto_faucet_token_cost = float(auto_faucet_token_cost_setting.setting_value)
    token_cost_after_boost = auto_faucet_token_cost * boostx
    reward_in_crypto = round((token_to_currency * auto_faucet_token_cost), 11)
    boost_charge_amount = round((commission_amount_function(reward_in_crypto, boost_charge)), 11)
    frequency_bonus_amount = round((bonus_percent_function(reward_in_crypto, frequency_bonus)), 11)
    reward_after_charge_bonus = round((reward_in_crypto + frequency_bonus_amount - boost_charge_amount), 11)
    level_bonus = round((bonus_percent_function(reward_in_crypto, user_level)), 11)
    auto_faucet_reward_with_commission = reward_after_charge_bonus + level_bonus
    auto_faucet_energy = float(auto_faucet_energy_setting.setting_value)
    auto_faucet_exp = int(auto_faucet_exp_setting.setting_value)
 
    context = { 
                'feature_auto_faucet' : feature_auto_faucet,
                'currency' : selected_currency,
                'frequency': frequencys,
                'frequency_bonus': frequency_bonus,
                'boost': boostx,
                'boost_charge': boost_charge,
                'auto_faucet_token_cost' : token_cost_after_boost,
                'auto_faucet_reward' : reward_after_charge_bonus,
                'level_bonus' : level_bonus,
                'auto_faucet_energy' : auto_faucet_energy,
               }


    if request.method == 'POST':
        
        # Updating values for sending to Database
        update_user_balance = token_balance - token_cost_after_boost
        update_last_auto_faucet_claim = int(time.time())
        auto_faucet_wait_from_db = int(profile.auto_faucet_wait)
        update_auto_faucet_wait = int(time.time()) + frequencys
        update_user_energy = user_energy + auto_faucet_energy
        update_user_exp = user_exp + auto_faucet_exp

        print(update_auto_faucet_wait)
        print(auto_faucet_wait_from_db)

        if auto_faucet_wait_from_db > update_last_auto_faucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True,
            )
            messages.error(request, "Time Violation Detected")
            return redirect("auto_faucet_claim" , key = key)
        else:
            if token_cost_after_boost > token_balance:
                messages.error(request, f"You don't have enough tokens. Minimum {token_cost_after_boost} tokens are required.")
                return redirect("auto_faucet")

            # POST data 
            username = profile.user
            address = address
            currency = currency_upper
            currency_code = currency_code
            transiction_id = str(uuid.uuid4())[:20]


            if payment_method == "faucetpay":
                
                if faucetpay_account == None:
                    messages.warning(request, "Please Update your FaucetPay E-mail Address.")
                    return redirect("auto_faucet_claim" , key = key)
                address = faucetpay_account
                try:
                    amount = float(auto_faucet_reward_with_commission)
                    exact_amount = "{:.11f}".format(amount)

                    # api_key = 'YOUR_FAUCETPAY_API_KEY'
                    api_key_setting = Setting.objects.get( setting_name = "faucetpay_api" )
                    api_key = api_key_setting.setting_value
                    satoshi_amount = float(amount * 100000000)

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
                    sender_setting = Setting.objects.get( setting_name = "website_name" )
                    sender = sender_setting.setting_value
                    total_paid_setting = Setting.objects.get( setting_name = "total_paid" )
                    total_paid = float(total_paid_setting.setting_value)
                    payment_in_dollar = round((amount * currency_to_dollar), 8)
                    updated_total_paid = total_paid + payment_in_dollar

                    if result_status == 200:
                        
                        # Updating User Account
                        Profile.objects.filter( uid = user_uid ).update(  
                            
                            balance = update_user_balance,
                            energy = update_user_energy,
                            exp = update_user_exp,
                            last_auto_faucet_claim = update_last_auto_faucet_claim,
                            auto_faucet_wait = update_auto_faucet_wait,

                        )

                        #Create the log
                        create_auto_faucet_log = Auto_faucet_history( 
                            user_uid = user_uid,
                            token_cost = token_cost_after_boost,
                            reward = auto_faucet_reward_with_commission,
                            currency = currency
                            )
                        create_auto_faucet_log.save()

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
                        messages.success(request, f"{exact_amount}{currency} has been paid to your FaucetPay Account.")
                        return redirect("auto_faucet_claim" , key = key)
                        


                    elif result_status in [456, 301]:

                        #Create new notification
                        create_new_notification = Notification( 
                            sender = sender,
                            username = username,
                            title = "Payment Failed.",
                            message = f"<p>Your payment has <strong>Failed</strong>. Because, {result_message} Your balance has been restored.</p>",
                            )
                        create_new_notification.save()
                        messages.warning(request, result_message)
                        return redirect("auto_faucet")

                    else:

                        #Create new notification
                        create_new_notification = Notification( 
                            sender = sender,
                            username = username,
                            title = "Payment Failed.",
                            message = "<p>Your payment has been <strong>Failed</strong>. Something went wrong, contact with admin.</p>",
                            )
                        create_new_notification.save()
                        # Updating User Account
                        Profile.objects.filter( uid = user_uid ).update(  
                            
                            balance = token_balance,

                        )
                        messages.warning(request, "Something went wrong, contact with admin.")
                        return redirect("auto_faucet")
                except Exception as e:
                    print(e)





        # CCPayment starts from here



            elif payment_method == "cwallet":
                if cwallet_account == None:
                    messages.warning(request, "Please Update your Cwallet E-mail Address.")
                    return redirect("auto_faucet_claim" , key = key)
                address = cwallet_account
                try:
                    amount = float(auto_faucet_reward_with_commission)
                    exact_amount = "{:.11f}".format(amount)
                    token_id = token_id_from_model
                    timestamp = str(int(time.time()))
                    # randomNum = str(random.randint(1000, 9999))

                    ccpayment_app_id_setting = Setting.objects.get( setting_name = "ccpayment_app_id" )
                    ccpayment_app_id = ccpayment_app_id_setting.setting_value
                    appId = ccpayment_app_id
                    ccpayment_app_secret_setting = Setting.objects.get( setting_name = "ccpayment_app_secret" )
                    ccpayment_app_secret = ccpayment_app_secret_setting.setting_value
                    appSecret = ccpayment_app_secret

                    payload = {
                        "token_id": token_id,
                        "address": address,
                        "merchant_order_id": transiction_id ,
                        "value": exact_amount,
                    }

                    json_payload = json.dumps(payload)
                    data_str = appId + appSecret + timestamp + json_payload
                    hashed_string = hashlib.sha256(data_str.encode('utf-8')).hexdigest()
                    url = "https://admin.ccpayment.com/ccpayment/v1/withdraw"

                    headers = {
                        "Content-Type": "application/json",
                        "Appid": appId,
                        "Timestamp": timestamp,
                        "Sign": hashed_string,
                    }

                    response = requests.post(
                        url,
                        headers=headers,
                        data=json_payload
                    )
                    result = response.json()
                    result_status = result['code']
                    result_message = result['msg']
                    sender_setting = Setting.objects.get( setting_name = "website_name" )
                    sender = sender_setting.setting_value
                    total_paid_setting = Setting.objects.get( setting_name = "total_paid" )
                    total_paid = float(total_paid_setting.setting_value)
                    payment_in_dollar = round((amount * currency_to_dollar), 8)
                    updated_total_paid = total_paid + payment_in_dollar


                    if result_status == 10000:
                                                
                        # Updating User Account
                        Profile.objects.filter( uid = user_uid ).update(  
                            
                            balance = update_user_balance,
                            energy = update_user_energy,
                            exp = update_user_exp,
                            last_auto_faucet_claim = update_last_auto_faucet_claim,
                            auto_faucet_wait = update_auto_faucet_wait,
                        )

                        #Create the log
                        create_auto_faucet_log = Auto_faucet_history( 
                            user_uid = user_uid,
                            token_cost = token_cost_after_boost,
                            reward = auto_faucet_reward_with_commission,
                            currency = currency
                            )
                        create_auto_faucet_log.save()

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
                        messages.success(request, f"{exact_amount}{currency} has been paid to your Cwallet Account.")
                        return redirect("auto_faucet_claim" , key = key)

                    else:

                        print(result)

                        #Create new notification
                        create_new_notification = Notification( 
                            sender = sender,
                            username = username,
                            title = "Payment Failed.",
                            message = "<p>Your payment has been <strong>Failed</strong>. Something went wrong, contact with admin.</p>",
                            )
                        create_new_notification.save()
                        messages.warning(request, "Something went wrong, contact with admin.")
                        return redirect("auto_faucet")
                except Exception as e:
                    print(e)

            else:
                # Updating User Account
                Profile.objects.filter( uid = user_uid ).update(  
                                
                    balance = token_balance,

                    )
                messages.warning(request, "Currently the only payment method is FaucetPay and Cwallet.")
                return redirect("auto_faucet_claim" , key = key)

    return render(request , "user/auto_faucet_claim.html" , context)