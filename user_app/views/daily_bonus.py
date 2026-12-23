from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Setting
from manager_app.models import Feature
from datetime import datetime, timedelta


@login_required(login_url='login')
def daily_bonus(request):
    profile = Profile.objects.get(user = request.user)
    coupon = profile.coupon
    last_daily_bonus_claim = profile.last_daily_bonus_claim
    time_now = datetime.now()
    time_left = (last_daily_bonus_claim + timedelta(hours=24))  - time_now
    time_left_seconds = int(time_left.total_seconds())

    feature_daily_bonus = Feature.objects.get( feature_name = "daily_bonus" )

    # Getting Settings 
    daily_coupon_reward_setting = Setting.objects.get( setting_name = "daily_coupon_reward" )
    coupon_to_token_setting = Setting.objects.get( setting_name = "coupon_to_token" )
    exp_to_coupon_setting = Setting.objects.get( setting_name = "exp_to_coupon" )
    coupon_to_energy_setting = Setting.objects.get( setting_name = "coupon_to_energy" )

    # Converting Settings Value 
    daily_coupon_reward = daily_coupon_reward_setting.setting_value
    coupon_to_token = coupon_to_token_setting.setting_value
    exp_to_coupon = exp_to_coupon_setting.setting_value
    coupon_to_energy = coupon_to_energy_setting.setting_value

    context = { 
            'time_left': time_left_seconds,
            'coupon': coupon,
            'daily_coupon_reward': daily_coupon_reward,
            'feature_daily_bonus': feature_daily_bonus,
            'coupon_to_token' : coupon_to_token,
            'exp_to_coupon' : exp_to_coupon,
            'coupon_to_energy' : coupon_to_energy,
            }
    

    if request.method == 'POST':

        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        user_coupon = profile.coupon
        last_daily_bonus_claim = profile.last_daily_bonus_claim

        x = int(daily_coupon_reward)
        time_now = datetime.now()
        updated_last_daily_bonus_claim = time_now
        updated_coupon = int(user_coupon + x)

        time_leftx = time_now - last_daily_bonus_claim
        time_left_secondsx = int(time_leftx.total_seconds())

        if time_left_secondsx < 86400:
            Profile.objects.filter( uid = user_uid ).update(
                is_account_banned = True,
            )
            messages.error(request, "Cheating has been detected in your activities. Your account has been Banned.")
            return redirect("daily_bonus")

        Profile.objects.filter( uid = user_uid ).update(  

                coupon = updated_coupon,
                last_daily_bonus_claim = updated_last_daily_bonus_claim,
            )
        messages.success(request, f"You claimed {x} Coupons successfully !!!")
        return redirect("daily_bonus")

    return render(request , "user/daily_bonus.html", context)



@login_required(login_url='login')
def convert_coupons(request):

    if request.method == 'POST':

        reward = request.POST.get('reward')
        amount = request.POST.get('amount')

        profile = Profile.objects.get(user = request.user)
        balance = profile.balance
        exp = profile.exp
        energy = profile.energy
        coupon = profile.coupon
        user_uid = profile.uid

        x = int(amount)
        updated_coupon = int(coupon - x)

        if x > coupon:
            messages.warning(request, "Insufficient Coupons !!! Please get coupons first.")
            return redirect("daily_bonus")
        
        if reward == "energy":
            coupon_to_energy_setting = Setting.objects.get( setting_name = "coupon_to_energy" )
            coupon_to_energy = int(coupon_to_energy_setting.setting_value)
            total_reward = x * coupon_to_energy
            updated_energy = energy + total_reward

            Profile.objects.filter( uid = user_uid ).update(  

                energy = updated_energy,
                coupon = updated_coupon,
            )
        
        elif reward == "exp":
            exp_to_coupon_setting = Setting.objects.get( setting_name = "exp_to_coupon" )
            exp_to_coupon = int(exp_to_coupon_setting.setting_value)

            eg_amount = 2 * exp_to_coupon

            if x%exp_to_coupon != 0:
                messages.warning(request, f"Invalid Amount !!! Please enter the amount which is multipication of the cost. E.G: enter amount = {eg_amount}, if 1 EXP = {exp_to_coupon} Coupons. Then you will get 2 EXP Points.")
                return redirect("daily_bonus")

            total_reward = int(x / exp_to_coupon)
            updated_exp = exp + total_reward

            Profile.objects.filter( uid = user_uid ).update(  

                exp = updated_exp,
                coupon = updated_coupon,
            )
        
        else:

            coupon_to_token_setting = Setting.objects.get( setting_name = "coupon_to_token" )
            coupon_to_token = int(coupon_to_token_setting.setting_value)
            total_reward = x * coupon_to_token
            updated_balance = balance + total_reward

            Profile.objects.filter( uid = user_uid ).update(  

                balance = updated_balance,
                coupon = updated_coupon,
            )

        messages.success(request, f"You got {total_reward} {reward}.")
        return redirect("daily_bonus")

    return redirect("daily_bonus")
