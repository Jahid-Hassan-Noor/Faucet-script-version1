from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Setting
from user_app.models import Lottery_history, Lottery_ticket
from manager_app.models import Feature
from django.http import HttpResponseRedirect
from django.db import transaction
from django.db.models import F


@login_required(login_url='login')
def lottery(request):

    recent_winners = Lottery_history.objects.all().order_by('lottery_draw_time')[:15:-1]
    feature_lottery = Feature.objects.get( feature_name = "lottery" )

    # Getting Settings 
    lottery_status_setting = Setting.objects.get( setting_name = "lottery_status" )
    lottery_set_draw_time_setting = Setting.objects.get( setting_name = "lottery_set_draw_time" )
    lottery_winners_setting = Setting.objects.get( setting_name = "lottery_winners" )
    lottery_winner1_reward_setting = Setting.objects.get( setting_name = "lottery_winner1_reward" )
    lottery_winner2_reward_setting = Setting.objects.get( setting_name = "lottery_winner2_reward" )
    lottery_winner3_reward_setting = Setting.objects.get( setting_name = "lottery_winner3_reward" )

    # Converting Settings Value 
    lottery_status = lottery_status_setting.setting_value
    lottery_set_draw_time = int(lottery_set_draw_time_setting.setting_value)
    lottery_winners = int(lottery_winners_setting.setting_value)
    lottery_winner1_reward = int(lottery_winner1_reward_setting.setting_value)
    lottery_winner2_reward = int(lottery_winner2_reward_setting.setting_value)
    lottery_winner3_reward = int(lottery_winner3_reward_setting.setting_value)

    context = { 
            'feature_lottery': feature_lottery,
            'lottery_status' : lottery_status,
            'lottery_set_draw_time' : lottery_set_draw_time,
            'lottery_winners': lottery_winners,
            'lottery_winner1_reward' : lottery_winner1_reward,
            'lottery_winner2_reward' : lottery_winner2_reward,
            'lottery_winner3_reward' : lottery_winner3_reward,
            'recent_winners' : recent_winners,
            }

    return render(request , "user/lottery.html", context)



@login_required(login_url='login')
def lottery_tickets(request):
    profile = Profile.objects.get(user = request.user)
    user_uid = profile.uid
    username = request.user.username

    feature_lottery = Feature.objects.get( feature_name = "lottery" )
    user_tickets = Lottery_ticket.objects.filter(username = username)    
    lottery_status_setting = Setting.objects.get( setting_name = "lottery_status" )
    lottery_ticket_price_setting = Setting.objects.get( setting_name = "lottery_ticket_price" )
    lottery_status = lottery_status_setting.setting_value
    lottery_ticket_price = int(lottery_ticket_price_setting.setting_value)

    if request.method == 'POST':

        try:
            x = int(request.POST.get('tickets'))
        except (TypeError, ValueError):
            messages.warning(request, "Enter a valid positive number of tickets.")
            return HttpResponseRedirect(request.path_info)
        if x <= 0 or lottery_ticket_price <= 0:
            messages.warning(request, "Enter a valid positive number of tickets.")
            return HttpResponseRedirect(request.path_info)

        total_price = x * lottery_ticket_price
        if total_price > profile.balance:
            messages.warning(request, "Insufficient Balance !!! Please earn tokens first.")
            return HttpResponseRedirect(request.path_info)

        with transaction.atomic():
            debited = Profile.objects.filter(
                uid = user_uid,
                balance__gte = total_price,
            ).update(
                balance = F('balance') - total_price,
            )
            if debited:
                last_ticket = Lottery_ticket.objects.order_by('-lucky_number').first()
                lucky_number = last_ticket.lucky_number if last_ticket else 99999999
                Lottery_ticket.objects.bulk_create([
                    Lottery_ticket(
                        username = username,
                        lucky_number = lucky_number + offset,
                    )
                    for offset in range(1, x + 1)
                ])

        if not debited:
            messages.warning(request, "Insufficient Balance !!! Please earn tokens first.")
            return HttpResponseRedirect(request.path_info)

        messages.success(request, f"You got {x} lottery tickets.")
        return HttpResponseRedirect(request.path_info)


    # Sending user data by context  
    context = { 
            'feature_lottery': feature_lottery,
            'lottery_status': lottery_status,
            'user_tickets': user_tickets,
            'lottery_ticket_price': lottery_ticket_price,
            }
    
    return render(request , "user/lottery_tickets.html" , context)
