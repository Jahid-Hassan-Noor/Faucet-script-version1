from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from datetime import date, datetime
import requests
import uuid
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from home.models import Setting, Profile
from django.contrib.sites.models import Site
from manager_app.models import Feature, Shortlink
from user_app.models import Shortlink_history, Shortlink_hash
from user_app.views.views_common_functions import bonus_percent_function, getting_referrer_profile_function, getting_referrer_referral_rewards_function, getting_referrer_uid_function


@login_required(login_url='login')
def shortlinks(request):
    today = date.today()
    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_level = profile.level
    level_bonus = user_level/10


    # Getting Settings 
    feature_shortlinks = Feature.objects.get( feature_name = "shortlinks" )
    available_shortlinks = Shortlink.objects.all()
    shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )

        # Converting Settings Value 
    shortlink_timeout = int(shortlink_timeout_setting.setting_value)


    claimed_shortlinks = Shortlink_history.objects.filter( Q(user_uid = user_uid) & Q(shortlink_claim_time__date = today) & Q(claims_left = 0) ).values("shortlink_uid")

    shortlink_uid_dict = dict(enumerate(claimed_shortlinks))

    try:
        for id in shortlink_uid_dict:
            for uid in shortlink_uid_dict[id]:
                claimed_already = shortlink_uid_dict[id][uid]
                available_shortlinks = available_shortlinks.filter(~Q(uid = claimed_already))
    except Exception as e:
        available_shortlinks = {}

        
    shortlinks_left = len(available_shortlinks)

    context = { 
                'feature_shortlinks' : feature_shortlinks,
                'shortlink_timeout' : shortlink_timeout,
                'shortlinks_left' : shortlinks_left,
                'available_shortlinks' : available_shortlinks,
                'user_uid' : user_uid,
                'level_bonus' : level_bonus,
               }

  
    return render(request , "user/shortlinks.html", context)





# Shortlink 2nd page 
@login_required(login_url='login')
def shortlink_claim_page(request):
    if request.method == 'POST':
        user_uid = request.POST.get('user-uid')
        shortlink_uid = request.POST.get('shortlink-uid')


        shortlink = Shortlink.objects.get(uid = shortlink_uid)
        api_token = shortlink.shortlink_api
        shortlink_website = shortlink.shortlink_website
        hash = str(uuid.uuid4())[:20]
        website_domain = Site.objects.get_current()

        long_url = f"{website_domain}/user/shortlink_end_page/{hash}/"


        response = requests.get(f"{shortlink_website}/api?api={api_token}&url={long_url}")
        json_data = response.json()

        if json_data['status'] == 'success':
            shortened_url = json_data['shortenedUrl']
            context = { 
                    'shortened_url' : shortened_url,
                }
            
                        #Create the log
            create_shortlink_log = Shortlink_hash( 
                user_uid = user_uid,
                shortlink_uid = shortlink_uid,
                hash = hash,
            )
            create_shortlink_log.save()
            return render(request , "user/shortlink_claim_page.html", context)
        
        else:
            error_message = json_data['message']
            messages.error(request, f"{error_message}.")
            return redirect("shortlinks")
    return redirect("error500")




    # Shortlink Destination Page 
def shortlink_end_page(request, uid):

    try:
        shortlink_hash = Shortlink_hash.objects.get(hash = uid)
    except:
        messages.error(request, "Something went wrong. Please try again.")
        return redirect("shortlinks")
    

    currently_claiming_shortlink = shortlink_hash.shortlink_uid
    user_uid = shortlink_hash.user_uid
    feature_shortlinks = Feature.objects.get( feature_name = "shortlinks" )

    context = { 
        'currently_claiming_shortlink' : currently_claiming_shortlink,
        'current_shortlink_secrete_token' : uid,
        'feature_shortlinks' : feature_shortlinks,
    }

    
    if request.method == 'POST':
        # Getting user account access
        profile = Profile.objects.get(uid = user_uid)
        user_balance = profile.balance
        user_energy = profile.energy
        user_level = profile.level
        user_exp = profile.exp
        referred_by = profile.referred_by

        try:
            shortlink_hash = Shortlink_hash.objects.get(hash = uid)
        except:
            messages.error(request, "Something went wrong. Please try again.")
            return redirect("shortlinks")
        shortlink_uid = shortlink_hash.shortlink_uid
        shortlink_start_time = shortlink_hash.shortlink_start_time

        time_now = datetime.now()

        total_time = time_now - shortlink_start_time
        total_seconds = total_time.total_seconds()
        shortlink_timeout_setting = Setting.objects.get( setting_name = "shortlink_timeout" )
        shortlink_timeout_session = int(shortlink_timeout_setting.setting_value)

        # Getting Referrer account access
        referrer_profile = getting_referrer_profile_function(referred_by)
        referral_rewards = getting_referrer_referral_rewards_function(referred_by)
        referrer_uid = getting_referrer_uid_function(referred_by)
        
        # Getting Settings 
        current_shortlink = Shortlink.objects.get(uid = shortlink_uid)
        shortlink_token = current_shortlink.token_reward
        shortlink_energy = current_shortlink.energy_reward
        shortlink_exp_setting = Setting.objects.get( setting_name = "shortlinks_exp_reward" )
        referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
        website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

        # Converting Settings Value 
        level_bonus = bonus_percent_function(shortlink_token, user_level/10)
        shortlink_exp = int(shortlink_exp_setting.setting_value)
        referral_commission = float(referral_commission_setting.setting_value)
        website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
        shortlink_token_with_commission = shortlink_token + level_bonus

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(shortlink_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_user_balance = user_balance + shortlink_token + level_bonus
        update_user_energy = user_energy + shortlink_energy
        update_user_exp = user_exp + shortlink_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + shortlink_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)


        if total_seconds > shortlink_timeout_session:

            return_message = "Claiming time-out."
            message_type = "Opps !!!"
            icon_type = "warning"

        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                energy = update_user_energy,
                exp = update_user_exp,
                updated_at = time_now,

            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )
            today = date.today()


            try:
                claimed_shortlink = Shortlink_history.objects.get( Q(user_uid = user_uid) & Q(shortlink_claim_time__date = today) & Q(shortlink_uid = shortlink_uid) & Q(claims_left__gt = 0) )
                if claimed_shortlink:
                    claims_left = claimed_shortlink.claims_left - 1
                    shortlink_history_uid = claimed_shortlink.uid
                    Shortlink_history.objects.filter( uid = shortlink_history_uid ).update(
                        claims_left = claims_left,
                    )
            except Exception as e:
                claiming_shortlink = Shortlink.objects.get( uid = shortlink_uid )
                claims_left = claiming_shortlink.max_claim_per_day - 1

                #Create the log
                create_shortlink_log = Shortlink_history( 
                    user_uid = user_uid,
                    shortlink_uid = shortlink_uid,
                    claims_left = claims_left,
                )
                create_shortlink_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            return_message = f"{shortlink_token_with_commission} tokens have been added to your balance."
            message_type = "Congratulaions..."
            icon_type = "success"

        s_hash = Shortlink_hash.objects.get(hash = uid)
        s_hash.delete()
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})

    return render(request , "user/shortlink_end_page.html", context)

