from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Setting
from manager_app.models import Feature
from user_app.models import Share
from datetime import date
from django.db.models import Q
from django.db import transaction
from django.db.models import F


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

    total_token = share_price + ((share_price/100)*share_profit)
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

        today = date.today()
        claimable_tokens = 0
        with transaction.atomic():
            shares = Share.objects.filter(
                share_owner = request.user.username,
                shares_left__gt = 0,
            )
            for share in shares:
                if not share.last_share_claimed:
                    continue
                not_claimed_days = (today - share.last_share_claimed).days
                claim_days = min(not_claimed_days, share.shares_left)
                if claim_days <= 0:
                    continue

                updated = Share.objects.filter(
                    uid = share.uid,
                    shares_left = share.shares_left,
                    last_share_claimed = share.last_share_claimed,
                ).update(
                    shares_left = F('shares_left') - claim_days,
                    last_share_claimed = today,
                )
                if updated:
                    claimable_tokens += tokens_per_day * claim_days

            if claimable_tokens:
                Profile.objects.filter(user = request.user).update(
                    balance = F('balance') + claimable_tokens,
                )
        messages.success(request, f"You claimed {claimable_tokens} tokens successfully !!!")
        return redirect("revenue_share")

    return render(request , "user/revenue_share.html", context)



@login_required(login_url='login')
def buy_shares(request):

    if request.method == 'POST':

        try:
            shares = int(request.POST.get('shares'))
        except (TypeError, ValueError):
            messages.warning(request, "Enter a valid positive number of shares.")
            return redirect("revenue_share")
        if shares <= 0:
            messages.warning(request, "Enter a valid positive number of shares.")
            return redirect("revenue_share")

        profile = Profile.objects.get(user = request.user)
        user_uid = profile.uid
        username = profile.user.username

                # Getting Settings 
        share_price_setting = Setting.objects.get( setting_name = "share_price" )
        total_share_days_setting = Setting.objects.get( setting_name = "total_share_days" )

        # Converting Settings Value 
        share_price = int(share_price_setting.setting_value)
        total_share_days = int(total_share_days_setting.setting_value)
        if share_price <= 0 or total_share_days <= 0:
            messages.error(request, "Share purchase is currently unavailable.")
            return redirect("revenue_share")
        x = int(shares * share_price)

        today = date.today()

        if x > profile.advertiser_balance:
            messages.warning(request, "Insufficient Advertiser Balance !!! Please Deposit Tokens first.")
            return redirect("deposit")

        with transaction.atomic():
            debited = Profile.objects.filter(
                uid = user_uid,
                advertiser_balance__gte = x,
            ).update(
                advertiser_balance = F('advertiser_balance') - x,
            )
            if debited:
                Share.objects.bulk_create([
                    Share(
                        share_owner = username,
                        shares_left = total_share_days,
                        last_share_claimed = today,
                    )
                    for _ in range(shares)
                ])

        if not debited:
            messages.warning(request, "Insufficient Advertiser Balance !!! Please Deposit Tokens first.")
            return redirect("deposit")

        messages.success(request, f"You got {shares} Shares.")
        return redirect("revenue_share")

    return redirect("revenue_share")
