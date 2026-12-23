from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature
from user_app.models import Lottery_history, Lottery_ticket
from home.models import Setting, Profile
from django.contrib.auth.models import User
import random


@staff_member_required(login_url='error500')
def manager_lottery(request):
    feature_settings = Feature.objects.get( feature_name = "lottery" )
    lottery_tickets = Lottery_ticket.objects.all()
    sold_tickets = len(lottery_tickets)

        # Getting Settings 
    lottery_status_setting = Setting.objects.get( setting_name = "lottery_status" )
    lottery_set_draw_time_setting = Setting.objects.get( setting_name = "lottery_set_draw_time" )
    lottery_winners_setting = Setting.objects.get( setting_name = "lottery_winners" )
    lottery_winner1_reward_setting = Setting.objects.get( setting_name = "lottery_winner1_reward" )
    lottery_winner2_reward_setting = Setting.objects.get( setting_name = "lottery_winner2_reward" )
    lottery_winner3_reward_setting = Setting.objects.get( setting_name = "lottery_winner3_reward" )
    lottery_ticket_price_setting = Setting.objects.get( setting_name = "lottery_ticket_price" )

    # Converting Settings Value 
    lottery_status = lottery_status_setting.setting_value
    lottery_set_draw_time = int(lottery_set_draw_time_setting.setting_value)
    lottery_winners = int(lottery_winners_setting.setting_value)
    lottery_winner1_reward = int(lottery_winner1_reward_setting.setting_value)
    lottery_winner2_reward = int(lottery_winner2_reward_setting.setting_value)
    lottery_winner3_reward = int(lottery_winner3_reward_setting.setting_value)
    lottery_ticket_price = int(lottery_ticket_price_setting.setting_value)

    context = {
        "feature_settings": feature_settings,
        "sold_tickets": sold_tickets,
        'lottery_status' : lottery_status,
        'lottery_set_draw_time' : lottery_set_draw_time,
        'lottery_winners': lottery_winners,
        'lottery_winner1_reward' : lottery_winner1_reward,
        'lottery_winner2_reward' : lottery_winner2_reward,
        'lottery_winner3_reward' : lottery_winner3_reward,
        'lottery_ticket_price' : lottery_ticket_price,
    }


    if request.method == 'POST':
        feature_checkbox = request.POST.get('feature_checkbox')
        feature_title = request.POST.get('feature_title')
        feature_description = request.POST.get('feature_description')
        feature_top_ads = request.POST.get('feature_top_ads')
        feature_bottom_ads = request.POST.get('feature_bottom_ads')
        feature_left_ads = request.POST.get('feature_left_ads')
        feature_right_ads = request.POST.get('feature_right_ads')

        checkbox_value = feature_checkbox == "on"

        Feature.objects.filter( feature_name = "lottery" ).update(  
                    is_on = checkbox_value,
                    feature_title = feature_title,
                    feature_description = feature_description,
                    top_ads = feature_top_ads,
                    bottom_ads = feature_bottom_ads,
                    left_ads = feature_left_ads,
                    right_ads = feature_right_ads,
                )


        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/lottery.html", context)




                    # Draw Lottery view

@staff_member_required(login_url='error500')
def manager_draw_lottery(request):

    def random_exclusion(start, stop, excluded) -> int:
    # Function for getting a random number with some numbers excluded
        excluded = set(excluded)
        value = random.randint(start, stop - len(excluded))
        for exclusion in tuple(excluded):
            if value < exclusion:
                break
            value += 1
        return value
    
    prefix = 100000000

    if request.method == 'POST':

        lottery_tickets = Lottery_ticket.objects.all()
        total_tickets = len(lottery_tickets)



                    # Getting Settings 
        lottery_winners_setting = Setting.objects.get( setting_name = "lottery_winners" )
        lottery_winner1_reward_setting = Setting.objects.get( setting_name = "lottery_winner1_reward" )
        lottery_winner2_reward_setting = Setting.objects.get( setting_name = "lottery_winner2_reward" )
        lottery_winner3_reward_setting = Setting.objects.get( setting_name = "lottery_winner3_reward" )

        # Converting Settings Value 
        lottery_winners = int(lottery_winners_setting.setting_value)
        lottery_winner1_reward = int(lottery_winner1_reward_setting.setting_value)
        lottery_winner2_reward = int(lottery_winner2_reward_setting.setting_value)
        lottery_winner3_reward = int(lottery_winner3_reward_setting.setting_value)
        
        if lottery_winners > total_tickets:
            messages.error(request, f"Draw cannot be done!!! Because not enough tickets have been sold. At least {lottery_winners} tickets need to sold. Wait for more tickets to be sold, or you can buy some tickets from the user section, and then you can perform the draw.")
            return redirect("manager_lottery")

        exclude = []

        for i in range(1, lottery_winners+1):
            lucky_number = random_exclusion(1, total_tickets, exclude)
            exclude.append(lucky_number)
            ticket_number = prefix + lucky_number
            winner = Lottery_ticket.objects.get(lucky_number = ticket_number)
            winner_username = winner.username
            if i == 1:
                position = "3rd"
                reward = lottery_winner3_reward
            elif i == 2:
                position = "2nd"
                reward = lottery_winner2_reward
            else:
                position = "1st"
                reward = lottery_winner1_reward

            user = User.objects.get(username = winner_username)
            profile = Profile.objects.get(user = user)
            user_balance = profile.balance

            updated_balance = int(user_balance) + reward

            # Adding tokens to user
            Profile.objects.filter( user = user ).update(
                    balance = updated_balance
                )
            
            #Create the option
            winner = Lottery_history( 
                winner_username = winner_username,
                winning_number = ticket_number,
                winner_reward = reward,
                position = position,
                
            )
            winner.save()


        Setting.objects.filter( setting_name = "lottery_status" ).update(  
                setting_value = "finished",
            )

        Lottery_ticket.objects.all().delete()
        messages.success(request, "Lottery Draw done Successfully.")
        return redirect("manager_lottery")
    return redirect("error500")



    # Start New Lottery View

@staff_member_required(login_url='error500')
def manager_start_lottery(request):
    if request.method == 'POST':
        lottery_winners = request.POST.get('lottery_winners')
        days = request.POST.get('days')
        hours = request.POST.get('hours')
        lottery_ticket_price = request.POST.get('lottery_ticket_price')
        lottery_winner1_reward = request.POST.get('lottery_winner1_reward')
        lottery_winner2_reward = request.POST.get('lottery_winner2_reward')
        lottery_winner3_reward = request.POST.get('lottery_winner3_reward')
        current_time = request.POST.get('current_time')

        try:
            lottery_winners = int(lottery_winners)
            days = int(days)
            hours = int(hours)
            lottery_ticket_price = int(lottery_ticket_price)
            lottery_winner1_reward = int(lottery_winner1_reward)
            lottery_winner2_reward = int(lottery_winner2_reward)
            lottery_winner3_reward = int(lottery_winner3_reward)
            current_time = int(current_time)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_lottery")
        

        # Time Calculations
        scheduled_time = current_time + (days * 86400) + (hours * 3600)

        
        Setting.objects.filter( setting_name = "lottery_status" ).update(  
                setting_value = "running",
            )
        
        Setting.objects.filter( setting_name = "lottery_winners" ).update(  
                setting_value = lottery_winners,
            )
        
        Setting.objects.filter( setting_name = "lottery_ticket_price" ).update(  
                setting_value = lottery_ticket_price,
            )
        
        Setting.objects.filter( setting_name = "lottery_set_draw_time" ).update(  
                setting_value = scheduled_time,
            )

        Setting.objects.filter( setting_name = "lottery_winner1_reward" ).update(  
                setting_value = lottery_winner1_reward,
            )

        Setting.objects.filter( setting_name = "lottery_winner2_reward" ).update(  
                setting_value = lottery_winner2_reward,
            )

        Setting.objects.filter( setting_name = "lottery_winner3_reward" ).update(  
                setting_value = lottery_winner3_reward,
            )

        messages.success(request, "New Lottery Started Successfully.")
        return redirect("manager_lottery")
    return redirect("error500")

