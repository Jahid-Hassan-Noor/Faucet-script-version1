from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@staff_member_required(login_url='error500')
def manager_all_users(request):
    all_users = Profile.objects.all()
    print(all_users)
    context = { 
            'users': all_users,
            }
    
    return render(request , "manager/all_users.html" ,  context)

def manager_banned_users(request):
    
    return render(request , "manager/banned_users.html")
