from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from manager_app.models import *
from user_app.views.views_common_functions import *


@staff_member_required(login_url='error500')
def manager_ptc(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')



        messages.error(request, "Invalid Credentials, Please try again.")
        return HttpResponseRedirect(request.path_info)
        
    return render(request , "manager/ptc.html")
