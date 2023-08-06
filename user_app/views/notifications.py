from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from home.models import Profile, Ads_code
from notifications.models import Notification
from django.core.paginator import Paginator

@login_required(login_url='login')
def notifications(request):
    profile = Profile.objects.get(user = request.user)
    username = profile.user
    all_notifications = Notification.objects.filter( username = username ).order_by('time')[::-1]
    paginator = Paginator(all_notifications, 15)
    page_number = request.GET.get('page')
    notifications = paginator.get_page(page_number)

        # Getting Ad-Codes
    notifications_top_setting = Ads_code.objects.get( code_tag = "notifications_top" )
    notifications_before_pagination_setting = Ads_code.objects.get( code_tag = "notifications_before_pagination" )
     
        # Ads-Codes 
    notifications_top = notifications_top_setting.ads_code
    notifications_before_pagination = notifications_before_pagination_setting.ads_code

    context = { 
            'notifications': notifications,
            'notifications_top': notifications_top,
            'notifications_before_pagination': notifications_before_pagination,
            }

    return render(request , "user/notifications.html", context)


@login_required(login_url='login')
def view_notification(request , uid):
    notification_details = Notification.objects.get(pk = uid)
    notification_details.is_seen = True
    notification_details.save()

    context = { 
        'notification_details': notification_details,
        }

    return render(request , "user/notification_details.html", context)


@login_required(login_url='login')
def delete_notification(request , uid):
    notification = Notification.objects.get(pk = uid)
    notification.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("notifications")