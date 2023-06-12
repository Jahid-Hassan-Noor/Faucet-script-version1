from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.views.views_common_functions import *


@login_required(login_url='login')
def settings(request):

    # Getting user account access
    profile = Profile.objects.get(user = request.user)
    user_username = profile.user

    if request.method == 'POST':
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')


        User.objects.filter(username = user_username).update(
            first_name = first_name,
            last_name = last_name,
        )
        messages.success(request, "Account Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "user/settings.html")
