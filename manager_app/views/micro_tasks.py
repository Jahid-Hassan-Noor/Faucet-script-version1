from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Micro_tasks_option, Feature


@staff_member_required(login_url='error500')
def manager_mtasks(request):
    feature_settings = Feature.objects.get( feature_name = "micro_tasks" )

    mtasks_options = Micro_tasks_option.objects.all()

    context = {
        "feature_settings": feature_settings,
        "mtasks_options": mtasks_options,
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

        Feature.objects.filter( feature_name = "ptc" ).update(  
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

    return render(request , "manager/micro_tasks.html", context)


                    # Micro Tasks Options handler

@staff_member_required(login_url='error500')
def manager_mtasks_options(request):

    if request.method == 'POST':
        option_name = request.POST.get('option_name')
        your_commission = request.POST.get('your_commission')
        minimum_views = request.POST.get('minimum_views')
        token_cost = request.POST.get('token_cost')
        extra_tokens_per_step = request.POST.get('extra_tokens_per_step')
        exp_per_step = request.POST.get('exp_per_step')

        option_name_check = Micro_tasks_option.objects.filter(option_name = option_name)

        if option_name_check.exists():
            messages.error(request, "This option name is already taken.")
            return redirect("manager_mtasks")
            
        #Create the option
        create_ptc_option = Micro_tasks_option( 
            option_name = option_name,
            your_commission = int(your_commission),
            minimum_views = int(minimum_views),
            token_cost = float(token_cost),
            extra_tokens_per_step = int(extra_tokens_per_step),
            exp_per_step = int(exp_per_step),
        )
        create_ptc_option.save()

        messages.success(request, "Created Successfully.")
        return redirect("manager_mtasks")

    return redirect("manager_mtasks")


@staff_member_required(login_url='error500')
def manager_mtasks_option_delete(request, uid):
    if request.method == 'POST':
        pi = Micro_tasks_option.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_mtasks")
    return redirect("error500")
