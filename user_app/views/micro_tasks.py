from django.shortcuts import render , redirect
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from home.models import Profile
from manager_app.models import Feature
from user_app.models import Micro_task , MT_submission, MT_history
from datetime import date, timedelta

@login_required(login_url='login')
def micro_tasks(request):
    today = date.today()
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    user_level = profile.level
    level_bonus = user_level/10

    # Getting Settings 
    feature_mt = Feature.objects.get( feature_name = "micro_tasks" )
    available_mts = Micro_task.objects.filter( Q(views_left__gt = 0) & Q( is_approved = True ))
    claimed_tasks = MT_history.objects.filter( Q(user_uid = user_uid) & Q(mt_claim_time__date = today) ).values("mt_uid")
    submitted_tasks = MT_submission.objects.filter(user_uid = user_uid).values("mt_uid")

    mt_uid_list1 = dict(enumerate(claimed_tasks))
    mt_uid_list2 = dict(enumerate(submitted_tasks))

    try:
        for id in mt_uid_list1:
            claimed_already = mt_uid_list1[id]["mt_uid"]
            available_mts = available_mts.filter(~Q(uid = claimed_already))
        for id in mt_uid_list2:
            submitted_already = mt_uid_list2[id]["mt_uid"]
            available_mts = available_mts.filter(~Q(uid = submitted_already))
    except Exception as e:
        available_mts = {}


    filtere_mts = dict(enumerate(available_mts.values("uid", "repeat_in")))
    for id in filtere_mts:
        repeat_in = filtere_mts[id]['repeat_in']
        mt_uid = filtere_mts[id]['uid']

        if repeat_in == 0:
            claimed_already = MT_history.objects.filter( Q(user_uid = user_uid) & Q(mt_uid = mt_uid) )
            if claimed_already.exists():
                available_mts = available_mts.filter(~Q(uid = mt_uid))
        elif repeat_in > 0:
            today = today = date.today()
            start_day = today - timedelta(days=repeat_in)
            claimed_already = MT_history.objects.filter( Q(user_uid = user_uid) & Q(mt_claim_time__range=(start_day, today)) )
            if claimed_already.exists():
                available_mts = available_mts.filter(~Q(uid = mt_uid))

    mts_left = len(available_mts)

    context = { 
                'feature_mt' : feature_mt,
                'mts_left' : mts_left,
                'available_mts' : available_mts,
                'level_bonus' :level_bonus,
               }

    return render(request , "user/micro_tasks.html", context)


@login_required(login_url='login')
def micro_task_details(request, uid):

    if request.method == 'POST':
        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid

        feature_mt = Feature.objects.get( feature_name = "micro_tasks" )
        today = date.today()
        claimed_mt = MT_history.objects.filter( Q(user_uid = user_uid) & Q( mt_uid = uid) & Q(mt_claim_time__date = today))
        submitted_mt = MT_submission.objects.filter( Q(user_uid = user_uid) & Q( mt_uid = uid) & Q(submission_time__date = today))
        if claimed_mt.exists():
            messages.warning(request, "You already claimed that Task.")
            return redirect("micro_tasks")
        
        if submitted_mt.exists():
            messages.warning(request, "You already submitted that Task.")
            return redirect("micro_tasks")

        # Getting Settings 
        mt = Micro_task.objects.get(pk = uid)
        steps = int(mt.steps)
        mt_link = mt.mt_link
        mt_title = mt.mt_title
        mt_description = mt.mt_description
        mt_option_name = mt.mt_option_name
        token_reward = mt.token_reward
        exp_per_step = mt.exp_per_step
        mt_uid = mt.uid
        mt_views_left = mt.views_left
        image_proof = mt.image_proof

        if mt_views_left <=0:
            messages.warning(request, "Sorry, This Task has already been completed.")
            return redirect("micro_tasks")
        
        messages.info(request, f"Follow the instructions and submit the proper proofs.")

        context = { 
                'feature_mt' : feature_mt,
                'steps' : steps,
                'mt_title' :mt_title,
                'mt_description' : mt_description,
                'mt_option_name' : mt_option_name,
                'token_reward' : token_reward,
                'exp_per_step' : exp_per_step,
                'mt_link' : mt_link,
                'mt_uid' : mt_uid,
                'image_proof' : image_proof,
               }
        return render(request , "user/mt_details.html", context)
    
    return redirect("error500")


@login_required(login_url='login')
def submit_micro_task(request):
    if request.method == 'POST':
        image_file = request.FILES.get('image')
        user_uid = request.POST.get('user_uid')
        mt_uid = request.POST.get('mt_uid')
        text_proof = request.POST.get('text_proof')
        profile = Profile.objects.get(uid = user_uid)
        username = profile.user

        mt = Micro_task.objects.get( uid = mt_uid)
        image_proof_required = mt.image_proof
        total_submissions = mt.total_submissions
        updated_ts = total_submissions + 1

        if image_proof_required:
            if image_file:

                    #Create new submission
                new_submission = MT_submission(
                    user_uid = user_uid,
                    username = username,
                    mt_uid = mt_uid,
                    text_proof = text_proof,
                    image_proof = image_file,
                    )
                new_submission.save()

            else:
                messages.warning(request, "Something went wrong, Please submit the proofs properly.")
                return redirect("micro_tasks")
        else:
            if image_file:
                image_proof = image_file
            else:
                image_proof = "no_image_uploaded.png"
                #Create new submission
            new_submission = MT_submission(
                user_uid = user_uid,
                username = username,
                mt_uid = mt_uid,
                text_proof = text_proof,
                image_proof = image_proof,
                )
            new_submission.save()


        Micro_task.objects.filter(uid = mt_uid).update(
            total_submissions = updated_ts,
            )
        messages.success(request, "Submitted Successfully, Waiting for Publisher to Approve.")
        return redirect("micro_tasks")
    return redirect("error500")