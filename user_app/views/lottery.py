from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Setting
from user_app.models import Lottery_history, Lottery_ticket
from manager_app.models import Feature
from django.http import HttpResponseRedirect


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
    balance = profile.balance
    user_uid = profile.uid
    username = request.user.username

    feature_lottery = Feature.objects.get( feature_name = "lottery" )
    user_tickets = Lottery_ticket.objects.filter(username = username)    
    lottery_status_setting = Setting.objects.get( setting_name = "lottery_status" )
    lottery_ticket_price_setting = Setting.objects.get( setting_name = "lottery_ticket_price" )
    lottery_status = lottery_status_setting.setting_value
    lottery_ticket_price = int(lottery_ticket_price_setting.setting_value)

    if request.method == 'POST':

        tickets = request.POST.get('tickets')

        x = int(tickets)

        total_price = x * lottery_ticket_price

        if total_price > balance:
            messages.warning(request, "Insufficient Balance !!! Please earn tokens first.")
            return HttpResponseRedirect(request.path_info)

        updated_balance = balance - total_price

        total_tickets = Lottery_ticket.objects.all()
        tickets_count = len(total_tickets)
        if tickets_count == 0 :
            lucky_number = 100000000

        else:
            last_ticket = Lottery_ticket.objects.last()
            last_ticket_number = last_ticket.lucky_number
            lucky_number = last_ticket_number
            
        for i in range(1, x+1):
            lucky_number = lucky_number + 1

                #buying tickets
            new_ticket = Lottery_ticket( 
                username = username,
                lucky_number = lucky_number,
                )
            new_ticket.save()

        Profile.objects.filter( uid = user_uid ).update(  

            balance = updated_balance,
        )


        messages.success(request, f"You got {tickets} lottery tickets.")
        return HttpResponseRedirect(request.path_info)


    # Sending user data by context  
    context = { 
            'feature_lottery': feature_lottery,
            'lottery_status': lottery_status,
            'user_tickets': user_tickets,
            'lottery_ticket_price': lottery_ticket_price,
            }
    
    return render(request , "user/lottery_tickets.html" , context)
