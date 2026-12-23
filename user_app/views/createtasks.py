from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.http import JsonResponse
from home.models import Ads_code, Profile , Setting
from user_app.models import Micro_task , MT_submission, MT_history
from manager_app.models import Feature, Micro_tasks_option
from datetime import date, datetime, timedelta
from notifications.models import Notification
from user_app.views.views_common_functions import bonus_percent_function , getting_referrer_profile_function , getting_referrer_referral_rewards_function , getting_referrer_uid_function

@login_required(login_url='login')
def create_tasks(request):

    mt_status = Feature.objects.get( feature_name = "micro_tasks" )
    mt_options = Micro_tasks_option.objects.all()

        # Getting Ad-Codes
    create_ads_before_create_new_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
    create_ads_before_create_new = create_ads_before_create_new_setting.ads_code

    context = {
        "mt_status": mt_status,
        "mt_options": mt_options,
        "create_ads_before_create_new": create_ads_before_create_new,
    }

    if request.method == 'POST':
        image_proof = request.POST.get('image_proof')
        mt_title = request.POST.get('title')
        mt_description = request.POST.get('description')
        mt_link = request.POST.get('link')
        mt_option_name = request.POST.get('option_name')
        total_views = request.POST.get('total_views')
        token_cost = request.POST.get('token_cost')
        steps = request.POST.get('steps')
        repeat_in = request.POST.get('repeat_in')

        checkbox_value = image_proof == "on"

            # Getting user account access
        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        username = profile.user
        advertiser_balance = profile.advertiser_balance

        if mt_option_name == "":
            messages.warning(request, "Please select an Ads option.")
            return HttpResponseRedirect(request.path_info)
    
        try:
            mt_option = Micro_tasks_option.objects.get(option_name = mt_option_name)
        except Exception as e:
            messages.warning(request, f"Selected Option {mt_option_name} is not found.")
            return HttpResponseRedirect(request.path_info)

        try:
            repeat_in_int = float(repeat_in)
            if 0 > repeat_in_int:
                messages.warning(request, f"Enter a valid number. Negative number is not allowed and it could ban your account.")
                return HttpResponseRedirect(request.path_info)
        except Exception as e:
            messages.warning(request, "Enter a valid number, Not any letter.")
            return HttpResponseRedirect(request.path_info)
        
        
        minimum_views_modal = mt_option.minimum_views
        extra_tokens_per_step = mt_option.extra_tokens_per_step
        extra_tokens = extra_tokens_per_step * int(steps)
        exp_per_step = mt_option.exp_per_step
        token_cost = mt_option.token_cost
        total_token_cost = token_cost * (int(total_views) + extra_tokens)
        owner_commission = mt_option.your_commission
        commission_amount = bonus_percent_function(token_cost, owner_commission)
        token_reward = int((token_cost + extra_tokens) - commission_amount)
        update_advertiser_balance = advertiser_balance - total_token_cost

        if minimum_views_modal > int(total_views):
            messages.warning(request, f"Minimum views of this option is {minimum_views_modal}.")
            return HttpResponseRedirect(request.path_info)
        
        if total_token_cost > advertiser_balance:
            messages.warning(request, f"Total cost of this Micro Task is {total_token_cost}. You don't have enough tokens in your advertiser balance.")
            return HttpResponseRedirect(request.path_info)
        

        #Create new ptc
        create_new_ptc = Micro_task(
            user_uid = user_uid,
            username = username,
            mt_title = mt_title,
            mt_description = mt_description,
            mt_link = mt_link,
            mt_option_name = mt_option_name,
            token_reward = token_reward,
            total_views = int(total_views),
            views_left = int(total_views),
            total_cost = total_token_cost,
            steps = int(steps),
            extra_tokens_per_step = int(extra_tokens_per_step),
            exp_per_step = int(exp_per_step),
            repeat_in = int(repeat_in),
            image_proof = checkbox_value,
            )
        create_new_ptc.save()
                # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  

            advertiser_balance = update_advertiser_balance,

        )
        messages.success(request, f"New Micro Task {mt_title} has been created.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/createtasks.html", context )



@login_required(login_url='login')
def manage_tasks(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    all_approved_tasks = Micro_task.objects.filter( Q(user_uid = user_uid) & Q( is_approved = True )).order_by('views_left')
    paginator = Paginator(all_approved_tasks, 15)
    page_number = request.GET.get('page')
    approved_tasks = paginator.get_page(page_number)

    pending_tasks = Micro_task.objects.filter( Q(user_uid = user_uid) & Q( is_approved = False ))
    mt_status= Feature.objects.get( feature_name = "micro_tasks" )
    
        # Getting Ad-Codes
    create_ads_before_create_new_setting = Ads_code.objects.get( code_tag = "create_ads_before_create_new" )
    
        # Ads-Codes 
    create_ads_before_create_new = create_ads_before_create_new_setting.ads_code

    context = { 
        'approved_tasks': approved_tasks,
        'pending_tasks': pending_tasks,
        "mt_status": mt_status,
        "create_ads_before_create_new": create_ads_before_create_new,
        }
    return render(request , "user/managetasks.html", context)


@login_required(login_url='login')
def delete_task(request, uid):

    mt = Micro_task.objects.get(pk = uid)
    user_uid = mt.user_uid
    profile = Profile.objects.get(uid = user_uid)
    advertiser_balance = profile.advertiser_balance
    total_cost = mt.total_cost
    total_views = mt.total_views
    views_left = mt.views_left
    if total_views == views_left:
        update_advertiser_balance = advertiser_balance + total_cost
                    # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  
            advertiser_balance = update_advertiser_balance,
        )
    mt.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manage_tasks")

@login_required(login_url='login')
def edit_task(request, uid):

    mt = Micro_task.objects.get(pk = uid)
    mt_status = Feature.objects.get( feature_name = "micro_tasks" )

    context = { 
        'mt': mt,
        "mt_status": mt_status,
        }
    
    if request.method == 'POST':
        mt_title = request.POST.get('title')
        mt_description = request.POST.get('description')
        image_proof = request.POST.get('image_proof')
        repeat_in = request.POST.get('repeat_in')

        checkbox_value = image_proof == "on"

        try:
            repeat_in_int = float(repeat_in)
            if 0 > repeat_in_int:
                messages.warning(request, f"Enter a valid number. Negative number is not allowed and it could ban your account.")
                return HttpResponseRedirect(request.path_info)
        except Exception as e:
            messages.warning(request, "Enter a valid number, Not any letter.")
            return HttpResponseRedirect(request.path_info)
        
                    # Updating MT Details
        Micro_task.objects.filter( uid = uid ).update(  
            mt_title = mt_title,
            mt_description = mt_description,
            image_proof = checkbox_value,
            repeat_in = int(repeat_in),
        )
        messages.success(request, "Edited Successfully.")
        return redirect("manage_tasks")
    return render(request , "user/edit_task.html", context)

@login_required(login_url='login')
def task_submissions(request, uid):

    mt_status = Feature.objects.get( feature_name = "micro_tasks" )
    task_submissions = MT_submission.objects.filter( Q(mt_uid = uid) & Q( is_approved = False )).order_by('uid')
    total_submissions = len(task_submissions)
    paginator = Paginator(task_submissions, 25)
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)

    context = { 
        'total_submissions': total_submissions,
        'submissions': submissions,
        'mt_status': mt_status,
        }
    return render(request , "user/task_submissions.html", context)


@login_required(login_url='login')
def submission_details(request, uid):
    if request.method == 'POST':
        mt_status = Feature.objects.get( feature_name = "micro_tasks" )

        mt_submission = MT_submission.objects.get(pk = uid)
        user_uid = mt_submission.user_uid
        mt_uid = mt_submission.mt_uid
        image_proof = mt_submission.image_proof
        text_proof = mt_submission.text_proof

        mt = Micro_task.objects.get(pk = mt_uid)
        views_left = mt.views_left
        total_views = mt.total_views

        profile = Profile.objects.get(uid = user_uid)
        username = profile.user.username
        country = profile.country


        context = { 
            'mt_status': mt_status,
            'username': username,
            'user_uid': user_uid,
            'sb_uid': uid,
            'country': country,
            'image_proof': image_proof.url,
            'text_proof': text_proof,
            'views_left': views_left,
            'total_views': total_views,
        }
        return render(request , "user/submission_details.html", context)
    return redirect("error500")


@login_required(login_url='login')
def approve_submission(request, user_uid, sb_uid):

    if request.method == 'POST':

        # Getting user account access
        profile = Profile.objects.get(uid = user_uid)
        username = profile.user.username
        user_balance = profile.balance
        user_level = profile.level
        user_exp = profile.exp
        referred_by = profile.referred_by

        # Getting Referrer account access
        referrer_profile = getting_referrer_profile_function(referred_by)
        referral_rewards = getting_referrer_referral_rewards_function(referred_by)
        referrer_uid = getting_referrer_uid_function(referred_by)
        

        # Getting MT Details
        sb = MT_submission.objects.get(uid = sb_uid)
        mt_uid = sb.mt_uid
        mt_ad = Micro_task.objects.get(uid = mt_uid)
        mt_title = mt_ad.mt_title
        mt_token = mt_ad.token_reward
        views_left = mt_ad.views_left
        steps = mt_ad.steps
        mt_exp = int(mt_ad.exp_per_step * steps)
        accepted_submissions = mt_ad.accepted_submissions
        updated_as = accepted_submissions + 1

        # Converting Settings Value 
        referral_commission_setting = Setting.objects.get( setting_name = "referral_commission" )
        website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )
        level_bonus = bonus_percent_function(mt_token, user_level/10)
        referral_commission = float(referral_commission_setting.setting_value)
        website_total_tokens_claimed = float(website_total_tokens_claimed_setting.setting_value)
        mt_token_with_commission = mt_token + level_bonus

        # Updating values for sending to Database
        commission_amount = bonus_percent_function(mt_token, referral_commission)
        update_referral_rewards = referral_rewards + commission_amount
        update_user_balance = user_balance + mt_token_with_commission
        update_user_exp = user_exp + mt_exp
        updated_website_total_tokens_claimed = website_total_tokens_claimed + mt_token
        updated_total_tokens = str(updated_website_total_tokens_claimed)
        updated_views_left = views_left - 1
        time_now = datetime.now()

            # Updating User Account
        Profile.objects.filter( uid = user_uid ).update(  

            balance = update_user_balance,
            exp = update_user_exp,
            updated_at = time_now,

        )
        Micro_task.objects.filter(uid = mt_uid).update(
            views_left = updated_views_left,
            accepted_submissions = updated_as,
        )

        #Create the log
        create_mt_log = MT_history( 
            user_uid = user_uid,
            mt_uid = mt_uid,
        )
        create_mt_log.save()

        if referrer_profile is not None:
            Profile.objects.filter( uid = referrer_uid ).update(
                referral_rewards = update_referral_rewards
            )

        Setting.objects.filter( setting_name = "website_total_tokens_claimed" ).update(
            setting_value = updated_total_tokens
        )

        sender = "Admin"
                #Create new notification
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Task Submission Approved.",
            message = f"<p>Your Task Submission has been <strong>Approved.</strong> The reward, <strong><i>{mt_token_with_commission} Tokens</i></strong>, have been added to your Balance. Task title: {mt_title}.</p>",
            )
        create_new_notification.save()
        sb.delete()

        messages.success(request, "Task Submission Approved Successfully.")
        return redirect("manage_tasks")
    return redirect("error500")



@login_required(login_url='login')
def reject_submission(request, user_uid, sb_uid):

    if request.method == 'POST':

        profile = Profile.objects.get(uid = user_uid)
        username = profile.user.username
        sb = MT_submission.objects.get(uid = sb_uid)
        mt_uid = sb.mt_uid
        mt_ad = Micro_task.objects.get(uid = mt_uid)
        mt_title = mt_ad.mt_title
        total_submissions = mt_ad.total_submissions
        updated_ts = total_submissions + 1
        rejected_submissions = mt_ad.rejected_submissions
        updated_rs = rejected_submissions + 1

        Micro_task.objects.filter(uid = mt_uid).update(
            rejected_submissions = updated_rs,
            total_submissions = updated_ts,
            )
                #Create new notification
        sender = "Admin"
        create_new_notification = Notification( 
            sender = sender,
            username = username,
            title = "Task Submission Rejected.",
            message = f"<p>Your Task Submission has been <strong>Rejected</strong>. Please read the <strong>Task Description</strong> very carefully and submit proof carefully. Task title: {mt_title}.</p>",
            )
        create_new_notification.save()
        sb.delete()

        messages.success(request, "Task Submission Rejected Successfully.")
        return redirect("manage_tasks")
