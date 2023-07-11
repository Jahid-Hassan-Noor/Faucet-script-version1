from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required


@staff_member_required(login_url='error500')
def manager_send_notifications(request):

    return render(request , "manager/send_notifications.html")
