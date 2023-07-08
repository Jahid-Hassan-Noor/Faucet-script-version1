from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from notifications.models import *
from user_app.views.views_common_functions import *
from django.core.paginator import Paginator

@login_required(login_url='login')
def notifications(request):
    profile = Profile.objects.get(user = request.user)
    username = profile.user
    all_notifications = Notification.objects.filter( username = username ).order_by('time')[::-1]
    # notifications = len(list(notifications_list))
    paginator = Paginator(all_notifications, 15)
    page_number = request.GET.get('page')
    notifications = paginator.get_page(page_number)
    context = { 
            'notifications': notifications,
            }

    return render(request , "user/notifications.html", context)