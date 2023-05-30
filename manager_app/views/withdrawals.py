from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from home.models import *
from user_app.models import *
from user_app.views.views_common_functions import *


@staff_member_required(login_url='error500')
def manager_withdrawals(request):
    
    return render(request , "manager/withdrawals.html")
