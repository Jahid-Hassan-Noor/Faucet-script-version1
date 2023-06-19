from user_app.views.views_common_functions import get_ip_address
from django.shortcuts import render, redirect
from django.contrib import messages
# from django.http import HttpResponseRedirect, HttpResponse
from django.contrib.auth import logout as auth_logout

def vpn_proxy_checker(get_response):
    def checking(request):
        if request.method == 'POST':
            ip_address = get_ip_address(request)
            if ip_address == "127.0.0.1":
                auth_logout(request)
                messages.error(request, "This IP Address is not allowed.")
                return redirect('/')
            print(ip_address)
        response = get_response(request)
        return response
    return checking
