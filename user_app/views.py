from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.sites.shortcuts import get_current_site
from unixtimestampfield.fields import UnixTimeStampField
from datetime import datetime
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
import time


# General functions which will be used in many views 
def referral_commission_function(a,b):
    divided_amount = a/100
    return divided_amount * b


# Function of Converting data in Million, Kilo
def convert_userdata_in_MK(a):
    # sourcery skip: extract-duplicate-method, lift-return-into-if
    if a > 10000 and a < 1000000 :
        converted_data = a / 1000
        round_data = round(converted_data,2)
        b = f"{round_data} K"
    elif a > 1000000 :
        converted_data = a / 1000000
        round_data = round(converted_data,2)
        b = f"{round_data} M"
    else:
        b = round(a,2)
    return (b)



# Create your views here.

@login_required(login_url='login')
def dashboard(request):
    profile = Profile.objects.get(user = request.user)
    current_site = get_current_site(request)

    # Getting User data from database
    my_referrals = profile.get_referred_porfiles()
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance
    get_user_energy = profile.energy
    get_user_referral_rewards = profile.referral_rewards


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)
    energy = convert_userdata_in_MK(get_user_energy)
    referral_rewards = convert_userdata_in_MK(get_user_referral_rewards)
    

    # Sending user data by context  
    context = { 'my_referrals': my_referrals,
                'current_site' : current_site,
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
                'energy' : energy,
                'referral_rewards' : referral_rewards,
               }
    
    if request.method == 'POST':

        user_uid = request.POST.get('user-uid')

        update_user_balance_by_referral_rewards = get_user_balance + get_user_referral_rewards
        update_user_referral_rewards = 0

        Profile.objects.filter( uid = user_uid ).update(  

            balance = update_user_balance_by_referral_rewards,
            referral_rewards = update_user_referral_rewards,
        )
        messages.success(request, f"{referral_rewards} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/dashboard.html" , context)

@login_required(login_url='login')
def withdraw(request):

    return render(request , "user/withdraw.html")

@login_required(login_url='login')
def faucet(request):

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_check = Profile.objects.filter(user = referred_by)
    if referrer_check.exists():
        referrer_profile = Profile.objects.get(user = referred_by)
        referral_rewards = referrer_profile.referral_rewards
        referrer_uid = referrer_profile.uid
    else:
        referrer_profile = None
        referral_rewards = 0
        referrer_uid = None
    
    # Name Settings 
    faucet_wait_get = "faucet_wait"
    faucet_coin_reward_get = "faucet_coin_reward"
    faucet_energy_reward_get = "faucet_energy_reward"
    referral_commission_get = "referral_commission"

    # Getting Settings 
    faucet_wait_setting = Setting.objects.get( setting_name = faucet_wait_get )
    faucet_coin_setting = Setting.objects.get( setting_name = faucet_coin_reward_get )
    faucet_energy_setting = Setting.objects.get( setting_name = faucet_energy_reward_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )

    # Converting Settings Value 
    faucet_wait = int(faucet_wait_setting.setting_value)
    faucet_coin = float(faucet_coin_setting.setting_value)
    faucet_energy = float(faucet_energy_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)

    context = { 'faucet_wait': faucet_wait,
                'faucet_coin' : faucet_coin,
                'faucet_energy' : faucet_energy,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')

        commission_amount = referral_commission_function(faucet_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_faucet_claim = int(current_time)
        faucet_wait_from_db = int(profile.faucet_wait)
        update_faucet_wait = int(current_time) + faucet_wait
        update_user_balance = user_balance + faucet_coin
        update_user_energy = user_energy + faucet_energy

        # print(last_faucet_claim)


        if faucet_wait_from_db > update_last_faucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")
        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                last_faucet_claim = update_last_faucet_claim,
                faucet_wait = update_faucet_wait,

            )
            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{faucet_coin} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/faucet.html" , context)

@login_required(login_url='login')
def autofaucet(request):
    
    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    autofaucet_violation_checker = int(profile.autofaucet_violation_checker)
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_check = Profile.objects.filter(user = referred_by)
    if referrer_check.exists():
        referrer_profile = Profile.objects.get(user = referred_by)
        referral_rewards = referrer_profile.referral_rewards
        referrer_uid = referrer_profile.uid
    else:
        referrer_profile = None
        referral_rewards = 0
        referrer_uid = None
    

    # Name Settings 
    autofaucet_wait_get = "autofaucet_wait"
    autofaucet_coin_reward_get = "autofaucet_coin_reward"
    autofaucet_energy_cost_get = "autofaucet_energy_cost"
    referral_commission_get = "referral_commission"

    # Getting Settings 
    autofaucet_wait_setting = Setting.objects.get( setting_name = autofaucet_wait_get )
    autofaucet_coin_setting = Setting.objects.get( setting_name = autofaucet_coin_reward_get )
    autofaucet_energy_cost_setting = Setting.objects.get( setting_name = autofaucet_energy_cost_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )

    # Converting Settings Value 
    autofaucet_wait = int(autofaucet_wait_setting.setting_value)
    autofaucet_coin = float(autofaucet_coin_setting.setting_value)
    autofaucet_energy_cost = float(autofaucet_energy_cost_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)

    context = { 'autofaucet_wait': autofaucet_wait,
                'autofaucet_coin' : autofaucet_coin,
                'autofaucet_energy_cost' : autofaucet_energy_cost,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')

        # Updating values to send to Database 
        commission_amount = referral_commission_function(autofaucet_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_autofaucet_claim = int(current_time)
        update_autofaucet_violation_checker = int(current_time) + autofaucet_wait
        update_user_energy = user_energy - autofaucet_energy_cost
        update_user_balance = user_balance + autofaucet_coin


        if autofaucet_violation_checker > update_last_autofaucet_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            messages.error(request, "Time Violation Detected")

        elif autofaucet_energy_cost > user_energy:
            messages.warning(request, "Not enough energy.")

        else:
            # Updating User Account in Database
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                last_autofaucet_claim = update_last_autofaucet_claim,
                autofaucet_violation_checker = update_autofaucet_violation_checker,
            )
            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            messages.success(request, f"{autofaucet_coin} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/autofaucet.html" , context)

@login_required(login_url='login')
def shortlinks(request):
    return render(request , "user/shortlinks.html")



            #    Rock Paper Scissors 

@login_required(login_url='login')
def rps(request):
    # sourcery skip: hoist-statement-from-if, merge-else-if-into-elif, remove-redundant-fstring

    # Getting user account access and user data
    profile = Profile.objects.get(user = request.user)
    user_balance = profile.balance
    user_energy = profile.energy
    last_rps_played = int(profile.last_rps_played)
    referred_by = profile.referred_by

    # Getting Referrer account access
    referrer_check = Profile.objects.filter(user = referred_by)
    if referrer_check.exists():
        referrer_profile = Profile.objects.get(user = referred_by)
        referral_rewards = referrer_profile.referral_rewards
        referrer_uid = referrer_profile.uid
    else:
        referrer_profile = None
        referral_rewards = 0
        referrer_uid = None
    

    # Name Settings 
    rps_coin_reward_get = "rps_coin_reward"
    rps_energy_cost_get = "rps_energy_cost"
    referral_commission_get = "referral_commission"

    # Getting Settings 
    rps_coin_setting = Setting.objects.get( setting_name = rps_coin_reward_get )
    rps_energy_cost_setting = Setting.objects.get( setting_name = rps_energy_cost_get )
    referral_commission_setting = Setting.objects.get( setting_name = referral_commission_get )

    # Converting Settings Value 
    rps_coin = float(rps_coin_setting.setting_value)
    rps_energy_cost = float(rps_energy_cost_setting.setting_value)
    referral_commission = float(referral_commission_setting.setting_value)

    context = { 'rps_coin' : rps_coin,
                'rps_energy_cost' : rps_energy_cost,
               }


    if request.method == 'POST':
        current_time = request.POST.get('current_time')
        rps_result = request.POST.get('rps_result')
        user_uid = request.POST.get('user_uid')

        # Updating values to send to Database 
        commission_amount = referral_commission_function(rps_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        rps_violation_checker = last_rps_played + 3
        update_last_rps_played = int(current_time)
        update_user_energy = user_energy - rps_energy_cost
        update_user_balance = user_balance + rps_coin


        if rps_violation_checker > update_last_rps_played:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            return_message = "Cheating has been detected in your activities."
            icon_type = "error"
            message_type = "Violation detected..."

        elif rps_result == "Draw":
                Profile.objects.filter( uid = user_uid ).update(  
                    last_rps_played = update_last_rps_played,
                )
                return_message = "Draw, Very close."
                icon_type = "warning"
                message_type = "Opps..."

        elif rps_result == "Lose":
            
            if rps_energy_cost > user_energy:
                # If user don't have enough energy 
                Profile.objects.filter( uid = user_uid ).update(  
                last_rps_played = update_last_rps_played,
                )
                return_message = "Not enough energy."
                icon_type = "warning"
                message_type = "Opps..."
            
            else:
                Profile.objects.filter( uid = user_uid ).update(  
                    energy = update_user_energy,
                    last_rps_played = update_last_rps_played,
                )
                return_message = "You lose, Better luck next time."
                icon_type = "warning"
                message_type = "Opps..."
        
        else:

            if rps_energy_cost > user_energy:
                # If user don't have enough energy 
                Profile.objects.filter( uid = user_uid ).update(  
                last_rps_played = update_last_rps_played,
                )
                return_message = "Not enough energy."
                icon_type = "warning"
                message_type = "Opps..."

            else:
                # Updating User Account in Database
                Profile.objects.filter( uid = user_uid ).update(  

                    balance = update_user_balance,
                    energy = update_user_energy,
                    last_rps_played = update_last_rps_played,

                )
                if referrer_profile is not None:
                    Profile.objects.filter( uid = referrer_uid ).update(
                        referral_rewards = update_referral_rewards
                    )
                return_message = f"{rps_coin} coins have been added to your balance."
                message_type = "Congratulaions..."
                icon_type = "success"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})


    return render(request , "user/rps.html" , context)

@login_required(login_url='login')
def offerwall(request):
    return render(request , "user/offerwall.html")

@login_required(login_url='login')
def ptc(request):
    return render(request , "user/ptc.html")

@login_required(login_url='login')
def createads(request):
    return render(request , "user/createads.html")

@login_required(login_url='login')
def manageads(request):
    return render(request , "user/manageads.html")

@login_required(login_url='login')
def profile(request):
    return render(request , "user/profile.html" )

@login_required(login_url='login')
def deposit(request):
    profile = Profile.objects.get(user = request.user)

    # Getting User data from database
    get_user_balance = profile.balance
    get_user_advertiser_balance = profile.advertiser_balance


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)

    

    # Sending user data by context  
    context = { 
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
               }
    
    if request.method == 'POST':

        user_uid = request.POST.get('user-uid')
        transfer_coin_amount = request.POST.get('transfer_coin_amount')

        update_user_balance_by_referral_rewards = get_user_balance + get_user_referral_rewards
        update_user_referral_rewards = 0

        Profile.objects.filter( uid = user_uid ).update(  

            balance = update_user_balance_by_referral_rewards,
            referral_rewards = update_user_referral_rewards,
        )
        messages.success(request, f"{k} coins have been added to your balance.")
        return HttpResponseRedirect(request.path_info)
    return render(request , "user/deposit.html" , context)

@login_required(login_url='login')
def settings(request):
    return render(request , "user/settings.html")

@login_required(login_url='login')
def history(request):
    return render(request , "user/history.html")