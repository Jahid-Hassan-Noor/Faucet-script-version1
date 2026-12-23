from django.shortcuts import render , redirect
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from home.models import Profile , Setting
from manager_app.models import Feature
from user_app.models import Ptc_ad , Ptc_history
from user_app.views.views_common_functions import bonus_percent_function , getting_referrer_profile_function , getting_referrer_referral_rewards_function , getting_referrer_uid_function
from datetime import date, datetime, timedelta

@login_required(login_url='login')
def ptc_window(request):
    # past_ptc_data = Ptc_history.objects.all()
    # for u in past_ptc_data:
    #     uid = u.uid
    #     log = Ptc_history.objects.get(uid = uid)
    #     log.delete()
    today = date.today()
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_level = profile.level
    level_bonus = user_level/10
    ptc_waitm = profile.ptc_wait

    time_now = datetime.now()
    ptc_wait = ptc_waitm - time_now
    ptc_waits = ptc_wait.total_seconds()

    # Getting Settings 
    feature = Feature.objects.get( feature_name = "ptc" )
    available_ptcs = Ptc_ad.objects.filter( Q(ptc_views_left__gt = 0) & Q( is_approved = True ) & Q( ad_type = "window" ))
    claimed_ptcs = Ptc_history.objects.filter( Q(user_uid = user_uid) & Q(ptc_claim_time__date = today) ).values("ptc_uid")

    ptc_uid_list = dict(enumerate(claimed_ptcs))

    try:
        for id in ptc_uid_list:
            claimed_already = ptc_uid_list[id]["ptc_uid"]
            available_ptcs = available_ptcs.filter(~Q(uid = claimed_already))
    except Exception as e:
        available_ptcs = {}

    ptcs_left = len(available_ptcs)

    context = { 
                'feature' : feature,
                'ptcs_left' : ptcs_left,
                'available_ptcs' : available_ptcs,
                'level_bonus' :level_bonus,
                'ptc_wait' : ptc_waits,
               }

    return render(request , "user/window_ads.html", context)


@login_required(login_url='login')
def ptc_window_ads_page(request, uid):

    if request.method == 'POST':
        user_uid = request.POST.get('user-uid')

        today = date.today()
        claimed_ptc = Ptc_history.objects.filter( Q(user_uid = user_uid) & Q( ptc_uid = uid) & Q(ptc_claim_time__date = today))
        if claimed_ptc.exists():
            messages.warning(request, "You already claimed that PTC.")
            return redirect("ptc")

        # Getting Settings 
        ptc_uid = Ptc_ad.objects.get(pk = uid)
        ptc_watch_time = int(ptc_uid.seconds_to_watch)
        ptc_link = ptc_uid.ptc_link
        ptc_uid_for_post = ptc_uid.uid
        ptc_views_left = ptc_uid.ptc_views_left

        if ptc_views_left <=0:
            messages.warning(request, "Sorry, This PTC Ad has already been completed.")
            return redirect("ptc")
        
        # Updating User Account
        time_now = datetime.now()
        ptc_wait = (time_now + timedelta(seconds = (ptc_watch_time + 5)))
        Profile.objects.filter( uid = user_uid ).update(  
            ptc_wait = ptc_wait,
        )

        messages.info(request, f"Wait {ptc_watch_time} seconds then collect your rewards.")

        context = { 
                'ptc_watch_time' : ptc_watch_time,
                'ptc_link' : ptc_link,
                'user_uid' : user_uid,
                'ptc_uid' : ptc_uid_for_post,
               }
        return render(request , "user/window_ads_page.html", context)
    
    return redirect("error500")


@login_required(login_url='login')
def ptc_window_claim_page(request):

    if request.method == 'POST':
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
        ptc_token = ptc_ad.token_reward
        ptc_views_left = ptc_ad.ptc_views_left
        ptc_exp_setting = Setting.objects.get( setting_name = "ptc_exp_reward" )
        referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
        website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

        # Converting Settings Value 
        level_bonus = bonus_percent_function(ptc_token, user_level/10)
        ptc_exp = int(ptc_exp_setting.setting_value)
        referral_commission = float(referral_commission_setting.setting_value)
        website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
        ptc_token_with_commission = ptc_token + level_bonus

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(ptc_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_user_balance = user_balance + ptc_token + level_bonus
        update_user_exp = user_exp + ptc_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + ptc_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)
        updated_ptc_views_left = ptc_views_left - 1

        # time for violation checking
        time_now = datetime.now()
        time_gap = ptc_wait - time_now
        total_seconds = time_gap.total_seconds()

        if total_seconds > ptc_watch_time:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True ,
            )
            return_message = "Cheating has been detected in your activities. Your account has been Banned."
            icon_type = "error"
            message_type = "Violation detected..."
        else:
                # Updating User Account
            Profile.objects.filter( uid = user_uid ).update(  

                balance = update_user_balance,
                exp = update_user_exp,
                updated_at = time_now,

            )
            Ptc_ad.objects.filter(uid = ptc_uid_from_post).update(
                ptc_views_left = updated_ptc_views_left
            )

            Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
                setting_value = updated_total_tokens
            )

            #Create the log
            create_ptc_log = Ptc_history( 
                user_uid = user_uid,
                ptc_uid = ptc_uid_from_post,
                status = 'Success',
                ptc_type = 'Window PTC',
            )
            create_ptc_log.save()

            if referrer_profile is not None:
                Profile.objects.filter( uid = referrer_uid ).update(
                    referral_rewards = update_referral_rewards
                )
            return_message = f"{ptc_token_with_commission} tokens have been added to your balance."
            message_type = "Congratulaions..."
            icon_type = "success"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})
    return redirect("error500")