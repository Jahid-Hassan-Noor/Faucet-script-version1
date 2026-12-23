from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature
from home.models import Setting
from user_app.models import Share
# from datetime import date, timedelta
# from django.db.models import Q

@staff_member_required(login_url='error500')
def manager_revenue_share(request):
    feature_settings = Feature.objects.get( feature_name = "revenue_share" )

        # Getting Settings 
    share_price_setting = Setting.objects.get( setting_name = "share_price" )
    total_share_days_setting = Setting.objects.get( setting_name = "total_share_days" )
    share_profit_setting = Setting.objects.get( setting_name = "share_profit" )

    # Converting Settings Value 
    share_price = int(share_price_setting.setting_value)
    total_share_days = int(total_share_days_setting.setting_value)
    share_profit = int(share_profit_setting.setting_value)

    # Share Stats 

    shares_sold = 0
    active_shares = 0
    expired_shares = 0

    try:
        shares = Share.objects.all()
        shares_sold = len(list(shares))
        expired_sharesx = Share.objects.filter( shares_left = 0)
        expired_shares = len(list(expired_sharesx))
        active_shares = shares_sold - expired_shares
        if notifications > 9:
            notifications = "9+"

    except Exception as e:
        pass

    context = {
        "feature_settings": feature_settings,
        'share_price' : share_price,
        'total_share_days': total_share_days,
        'share_profit' : share_profit,
        'shares_sold' : shares_sold,
        'active_shares' : active_shares,
        'expired_shares' :expired_shares,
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

        Feature.objects.filter( feature_name = "daily_bonus" ).update(  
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

    return render(request , "manager/revenue_share.html", context)




                    # Updating Daily Bonus Settings view

@staff_member_required(login_url='error500')
def manager_revenue_share_settings(request):

    if request.method == 'POST':
        share_price = request.POST.get('share_price')
        total_share_days = request.POST.get('total_share_days')
        share_profit = request.POST.get('share_profit')

        try:
            share_price = int(share_price)
            total_share_days = int(total_share_days)
            share_profit = int(share_profit)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_daily_bonus")

        
        Setting.objects.filter( setting_name = "share_price" ).update(  
                setting_value = share_price,
            )
        
        Setting.objects.filter( setting_name = "total_share_days" ).update(  
                setting_value = total_share_days,
            )

        Setting.objects.filter( setting_name = "share_profit" ).update(  
                setting_value = share_profit,
            )

        messages.success(request, "Settings Updated Successfully.")
        return redirect("manager_revenue_share")
    return redirect("error500")

