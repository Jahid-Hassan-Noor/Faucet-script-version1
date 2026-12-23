from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Setting
from manager_app.models import Feature
from user_app.models import Share
from datetime import date
from django.db.models import Q


@login_required(login_url='login')
def revenue_share(request):
    profile = Profile.objects.get(user = request.user)
    last_daily_bonus_claim = profile.last_daily_bonus_claim

    feature_revenue_share = Feature.objects.get( feature_name = "revenue_share" )

    # Getting Settings 
    share_price_setting = Setting.objects.get( setting_name = "share_price" )
    total_share_days_setting = Setting.objects.get( setting_name = "total_share_days" )
    share_profit_setting = Setting.objects.get( setting_name = "share_profit" )

    # Converting Settings Value 
    share_price = int(share_price_setting.setting_value)
    total_share_days = int(total_share_days_setting.setting_value)
    share_profit = int(share_profit_setting.setting_value)

    total_token = share_price + ((share_price/100)*20)
    tokens_per_day = int(total_token/total_share_days)

        # Defining dates
    today = date.today()
    owner_shares = Share.objects.filter( Q(share_owner = profile) & ~Q(shares_left = 0) ).values("uid")
    owner_shares_dict = dict(enumerate(owner_shares))
    shares_count = len(owner_shares)
    claimable_tokens = 0
    if owner_shares_dict != 0:
        for i in owner_shares_dict:
            for j in owner_shares_dict[i]:
                share_uid = owner_shares_dict[i][j]
                share = Share.objects.get(uid = share_uid)
                last_claim = share.last_share_claimed
                shares_left = share.shares_left
                not_claimed = today - last_claim
                not_claimed_days = not_claimed.days
                if shares_left > not_claimed_days:
                    claimable_tokens = claimable_tokens + (tokens_per_day * not_claimed_days)
                else:
                    claimable_tokens = claimable_tokens + (tokens_per_day * shares_left)



    context = { 
            'last_daily_bonus_claim': last_daily_bonus_claim,
            'share_price': share_price,
            'feature_revenue_share': feature_revenue_share,
            'share_profit' : share_profit,
            'total_share_days' : total_share_days,
            'claimable_tokens' : claimable_tokens,
            'tokens_per_day' : tokens_per_day,
            'shares_count' :shares_count,
            }
    

    if request.method == 'POST':

        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        user_balance = profile.balance

        today = date.today()
        claimable_tokens = 0
        if owner_shares_dict != 0:
            for i in owner_shares_dict:
                for j in owner_shares_dict[i]:
                    share_uid = owner_shares_dict[i][j]
                    print(share_uid)
                    share = Share.objects.get(uid = share_uid)
                    shares_left = share.shares_left
                    last_claim = share.last_share_claimed
                    not_claimed = today - last_claim
                    not_claimed_days = not_claimed.days
                    if shares_left > not_claimed_days:
                        updated_share_profit_left = shares_left - not_claimed_days
                        print(updated_share_profit_left)
                        claimable_tokens = claimable_tokens + (tokens_per_day * not_claimed_days)
                    else:
                        updated_share_profit_left = 0
                        claimable_tokens = claimable_tokens + (tokens_per_day * shares_left)
 
                    Share.objects.filter( uid = share_uid ).update(  

                            shares_left = updated_share_profit_left,
                            last_share_claimed = today,
                        )
        updated_balance = user_balance + claimable_tokens
        Profile.objects.filter( uid = user_uid ).update(  

                balance = updated_balance,
            )
        messages.success(request, f"You claimed {claimable_tokens} tokens successfully !!!")
        return redirect("revenue_share")

    return render(request , "user/revenue_share.html", context)



@login_required(login_url='login')
def buy_shares(request):

    if request.method == 'POST':

        shares = request.POST.get('shares')


        profile = Profile.objects.get(user = request.user)
        advertiser_balance = profile.advertiser_balance
        user_uid = profile.uid
        username = profile.user.username

                # Getting Settings 
        share_price_setting = Setting.objects.get( setting_name = "share_price" )
        total_share_days_setting = Setting.objects.get( setting_name = "total_share_days" )

        # Converting Settings Value 
        share_price = int(share_price_setting.setting_value)
        total_share_days = int(total_share_days_setting.setting_value)

        shares = int(shares)

        x = int(shares * share_price)

        today = date.today()

        if x > advertiser_balance:
            messages.warning(request, "Insufficient Advertiser Balance !!! Please Deposit Tokens first.")
            return redirect("deposit")
        
        for i in range(shares):
            create_new_share = Share( 
                share_owner = username,
                shares_left = total_share_days,
                last_share_claimed = today,

            )
            create_new_share.save()


        updated_balance = advertiser_balance - x

        Profile.objects.filter( uid = user_uid ).update(  

            advertiser_balance = updated_balance,
        )

        messages.success(request, f"You got {shares} Shares.")
        return redirect("revenue_share")

    return redirect("revenue_share")
