from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from datetime import date
import requests
import uuid
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from home.models import *
from manager_app.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def shortlinks(request):
    today = date.today()
    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid

    # Getting Settings 
    feature_shortlinks = Feature.objects.get( feature_name = "shortlinks" )
    available_shortlinks = Shortlink.objects.all()
    shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )

        # Converting Settings Value 
    shortlink_timeout = int(shortlink_timeout_setting.setting_value)


    claimed_shortlinks = Shortlink_history.objects.filter( Q(user_uid = user_uid) & Q(shortlink_claim_time__date = today) ).values("shortlink_uid")

    shortlink_uid_list = dict(enumerate(claimed_shortlinks))

    try:
        for id in shortlink_uid_list:
            for uid in shortlink_uid_list[id]:
                claimed_already = shortlink_uid_list[id][uid]
                available_shortlinks = available_shortlinks.filter(~Q(uid = claimed_already))
    except Exception as e:
        available_shortlinks = {}

    shortlinks_left = len(available_shortlinks)

    print(claimed_shortlinks)
    print(shortlink_uid_list)
    context = { 
                'feature_shortlinks' : feature_shortlinks,
                'shortlink_timeout' : shortlink_timeout,
                'shortlinks_left' : shortlinks_left,
                'available_shortlinks' : available_shortlinks,
               }

  
    return render(request , "user/shortlinks.html", context)




@login_required(login_url='login')
def shortlink_claim_page(request):
    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')
        shortlink_uid = request.POST.get('shortlink-uid')

        # Getting Settings
        shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )

        # Settings Value 
        shortlink_timeout = int(shortlink_timeout_setting.setting_value)

        # Updating Data for Database 
        updated_shortlink_timeout = int(current_time) + shortlink_timeout


        shortlink = Shortlink.objects.get(uid = shortlink_uid)
        api_token = shortlink.shortlink_api
        shortlink_website_with_api_link = shortlink.shortlink_website_with_api_link
        current_shortlink_secrete_token = str(uuid.uuid4())[:20]
        # website_domain = Site.objects.get( id = 1 )
        long_url = "try2link.com"
        # website_domain = "https://try2link.com"
        # url_to_shorten = "https://try2link.com/"
        # long_url = f"{website_domain}/user/shortlink_end_page/{current_shortlink_secrete_token}/"

        print(f'{shortlink_website_with_api_link}')


        response = requests.get(f"{shortlink_website_with_api_link}?api={api_token}&url={long_url}")
        json_data = response.json()
        print(json_data)

        if json_data['status'] == 'success':
            shortened_url = json_data['shortenedUrl']
            context = { 
                    'shortened_url' : shortened_url,
                }
                    # Updating User Account in Database
            Profile.objects.filter( uid = user_uid ).update(  

                shortlink_timeout = updated_shortlink_timeout,
                current_shortlink_secrete_token = current_shortlink_secrete_token,
                currently_claiming_shortlink = shortlink_uid,
            )
            messages.success(request, f"{shortened_url}")
            return render(request , "user/shortlink_claim_page.html", context)
        
        else:
            error_message = json_data['message']
            messages.error(request, f"{error_message}.")
            return redirect("shortlinks")
    return redirect("error500")

@login_required(login_url='login')
def shortlink_end_page(request, current_shortlink_secrete_token):

    user = Profile.objects.get(current_shortlink_uid = current_shortlink_secrete_token)

    if user is None:
        messages.error(request, "Something went wrong. Please try again.")
        return redirect("shortlinks")
    
    
    currently_claiming_shortlink = user.currently_claiming_shortlink
    shortlink_timeout = user.shortlink_timeout
    feature_shortlinks = Feature.objects.get( feature_name = "shortlinks" )

    context = { 
        'currently_claiming_shortlink' : currently_claiming_shortlink,
        'feature_shortlinks' : feature_shortlinks,
    }

    
    if request.method == 'POST':
        current_time = request.POST.get('current_time')
        user_uid = request.POST.get('user_uid')
        shortlink_uid_from_post = request.POST.get('shortlink_uid')

        # Getting user account access
        profile = Profile.objects.get(uid = user_uid)
        user_balance = profile.balance
        user_energy = profile.energy
        user_level = profile.level
        user_exp = profile.exp
        referred_by = profile.referred_by
        shortlink_timeout = profile.shortlink_timeout

        # Getting Referrer account access
        referrer_profile = getting_referrer_profile_function(referred_by)
        referral_rewards = getting_referrer_referral_rewards_function(referred_by)
        referrer_uid = getting_referrer_uid_function(referred_by)
        

        # Getting Settings 
        current_shortlink = Shortlink.objects.get(uid = shortlink_uid_from_post)
        shortlink_coin = current_shortlink.coin_reward
        shortlink_energy = current_shortlink.energy_reward
        shortlink_exp_setting = Setting.objects.get( setting_name = "shortlink_exp_reward" )
        referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
        website_total_coins_claimed_setting = Setting.objects.get( setting_name = "website_total_coins_claimed" )

        # Converting Settings Value 
        level_bonus = bonus_percent_function(shortlink_coin, user_level)
        shortlink_exp = int(shortlink_exp_setting.setting_value)
        referral_commission = float(referral_commission_setting.setting_value)
        website_total_coins_claimed = float(website_total_coins_claimed_setting.setting_value)
        shortlink_coin_with_commission = shortlink_coin + level_bonus

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(shortlink_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_shortlink_claim = int(current_time)
        update_user_balance = user_balance + shortlink_coin + level_bonus
        update_user_energy = user_energy + shortlink_energy
        update_user_exp = user_exp + shortlink_exp
        updated_website_total_coins_claimed = website_total_coins_claimed + shortlink_coin
        updated_total_coins = str(updated_website_total_coins_claimed)

        if shortlink_timeout < update_last_shortlink_claim:

            return_message = "Shortlink claim time-out."
            icon_type = "error"
            message_type = "Time-out"
        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                exp = update_user_exp,
                last_shortlink_claim = update_last_shortlink_claim,

            )

            Setting.objects.filter( setting_name = "website_total_coins_claimed" ).update(
                setting_value = updated_total_coins
            )

            #Create the log
            create_shortlink_log = Shortlink_history( 
                user_uid = user_uid,
                shortlink_uid = shortlink_uid_from_post,
            )
            create_shortlink_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            return_message = f"{shortlink_coin_with_commission} coins have been added to your balance."
            message_type = "Congratulaions..."
            icon_type = "success"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})


    return render(request , "user/shortlink_end_page.html", context)