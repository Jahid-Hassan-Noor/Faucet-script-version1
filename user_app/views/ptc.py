from django.shortcuts import render , redirect
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from home.models import *
from manager_app.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def ptc(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid

    # Getting Settings 
    ptc_status = Feature.objects.get( feature_name = "ptc" )
    available_ptcs = Ptc_ad.objects.filter( ptc_views_left__gt = 0 )
    claimed_ptcs = Ptc_history.objects.filter( user_uid = user_uid ).values("ptc_uid")

    ptc_uid_list = dict(enumerate(claimed_ptcs))

    try:
        for id in ptc_uid_list:
            for uid in ptc_uid_list[id]:
                claimed_already = ptc_uid_list[id][uid]
                available_ptcs = available_ptcs.filter(~Q(uid = claimed_already))
    except Exception as e:
        available_ptcs = {}

    ptcs_left = len(available_ptcs)

    print(claimed_ptcs)
    print(ptc_uid_list)

    context = { 
                'ptc_status' : ptc_status,
                'ptcs_left' : ptcs_left,
                'available_ptcs' : available_ptcs,

               }

    return render(request , "user/ptc.html", context)


@login_required(login_url='login')
def ptc_ads_page(request, uid):

    if request.method == 'POST':
        current_time = request.POST.get('current-time')
        user_uid = request.POST.get('user-uid')

        # Getting Settings 
        ptc_uid = Ptc_ad.objects.get(pk = uid)
        ptc_watch_time = ptc_uid.seconds_to_watch
        ptc_link = ptc_uid.ptc_link
        ptc_uid_for_post = ptc_uid.uid

        # Updating values for sending to Database
        updated_ptc_wait = int(current_time) + ptc_watch_time + 1

        # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  

            ptc_wait = updated_ptc_wait,

        )
        
        messages.info(request, f"Wait {ptc_watch_time} seconds then collect your rewards.")

        context = { 
                'updated_ptc_wait' :updated_ptc_wait,
                'ptc_link' :ptc_link,
                'user_uid' : user_uid,
                'ptc_uid' : ptc_uid_for_post,

               }
        return render(request , "user/ptc_ads_page.html", context)
    
    return redirect("error500")


@login_required(login_url='login')
def ptc_claim_page(request):

    if request.method == 'POST':
        current_time = request.POST.get('current_time')
        user_uid = request.POST.get('user_uid')
        ptc_uid_from_post = request.POST.get('ptc_uid')

        # Getting user account access
        profile = Profile.objects.get(uid = user_uid)
        user_balance = profile.balance
        user_level = profile.level
        user_exp = profile.exp
        referred_by = profile.referred_by
        ptc_wait = profile.ptc_wait

        # Getting Referrer account access
        referrer_profile = getting_referrer_profile_function(referred_by)
        referral_rewards = getting_referrer_referral_rewards_function(referred_by)
        referrer_uid = getting_referrer_uid_function(referred_by)
        

        # Getting Settings 
        ptc_ad = Ptc_ad.objects.get(uid = ptc_uid_from_post)
        ptc_watch_time = ptc_ad.seconds_to_watch
        ptc_coin = ptc_ad.coin_reward
        ptc_views_left = ptc_ad.ptc_views_left
        ptc_exp_setting = Setting.objects.get( setting_name = "ptc_exp_reward" )
        referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
        website_total_coins_claimed_setting = Setting.objects.get( setting_name = "website_total_coins_claimed" )

        # Converting Settings Value 
        level_bonus = bonus_percent_function(ptc_coin, user_level)
        ptc_exp = int(ptc_exp_setting.setting_value)
        referral_commission = float(referral_commission_setting.setting_value)
        website_total_coins_claimed = float(website_total_coins_claimed_setting.setting_value)
        ptc_coin_with_commission = ptc_coin + level_bonus

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(ptc_coin, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_last_ptc_claim = int(current_time)
        update_user_balance = user_balance + ptc_coin + level_bonus
        update_user_exp = user_exp + ptc_exp
        updated_website_total_coins_claimed = website_total_coins_claimed + ptc_coin
        updated_total_coins = str(updated_website_total_coins_claimed)
        updated_ptc_views_left = ptc_views_left - 1

        if ptc_wait > update_last_ptc_claim:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            return_message = "Cheating has been detected in your activities."
            icon_type = "error"
            message_type = "Violation detected..."
        else:
            # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                exp = update_user_exp,
                last_ptc_claim = update_last_ptc_claim,

            )
            Ptc_ad.objects.filter(uid = ptc_uid_from_post).update(
                ptc_views_left = updated_ptc_views_left
            )

            Setting.objects.filter( setting_name = "website_total_coins_claimed" ).update(
                setting_value = updated_total_coins
            )

            #Create the log
            create_ptc_log = Ptc_history( 
                user_uid = user_uid,
                ptc_uid = ptc_uid_from_post,
            )
            create_ptc_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            return_message = f"{ptc_coin_with_commission} coins have been added to your balance."
            message_type = "Congratulaions..."
            icon_type = "success"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})
    return redirect("error500")