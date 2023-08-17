from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature, Auto_faucet_boost, Auto_faucet_frequency


@staff_member_required(login_url='error500')
def manager_auto_faucet(request):
    feature_settings = Feature.objects.get( feature_name = "auto_faucet" )
    auto_faucet_frequencies = Auto_faucet_frequency.objects.all()
    auto_faucet_boosts = Auto_faucet_boost.objects.all()

    context = {
        "feature_settings": feature_settings,
        "auto_faucet_boosts" : auto_faucet_boosts,
        "auto_faucet_frequencies" : auto_faucet_frequencies,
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

        Feature.objects.filter( feature_name = "auto_faucet" ).update(  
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

    return render(request , "manager/auto_faucet.html", context)



                    # Frequency Options handler

@staff_member_required(login_url='error500')
def manager_auto_faucet_frequency(request):

    if request.method == 'POST':
        time = request.POST.get('time')
        frequency_bonus = request.POST.get('frequency_bonus')

        option_check = Auto_faucet_frequency.objects.filter(time = time)

        if option_check.exists():
            messages.error(request, "This option is already exits.")
            return redirect("manager_auto_faucet")
        
        
        try:
            time = int(time)
            frequency_bonus = float(frequency_bonus)
        except Exception:
            messages.warning(request, "Please enter a valid number.")
            return redirect("manager_auto_faucet")
            
        #Create the option
        create_option = Auto_faucet_frequency( 
            time = time,
            frequency_bonus = frequency_bonus,
        )
        create_option.save()

        messages.success(request, "Created Successfully.")
        return redirect("manager_auto_faucet")
    return redirect("manager_auto_faucet")


@staff_member_required(login_url='error500')
def manager_auto_faucet_frequency_delete(request, uid):
    if request.method == 'POST':
        pi = Auto_faucet_frequency.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_auto_faucet")
    return redirect("error500")



                    # Boost Options handler

@staff_member_required(login_url='error500')
def manager_auto_faucet_boost(request):

    if request.method == 'POST':
        boost = request.POST.get('boost')
        boost_charge = request.POST.get('boost_charge')

        option_name_check = Auto_faucet_boost.objects.filter(boost = boost)

        if option_name_check.exists():
            messages.error(request, "This option is already exits.")
            return redirect("manager_auto_faucet")
        
        try:
            boost = float(boost)
            boost_charge = float(boost_charge)
        except Exception:
            messages.warning(request, "Please enter a valid number.")
            return redirect("manager_auto_faucet")
            
        #Create the option
        create_option = Auto_faucet_boost( 
            boost = boost,
            boost_charge = boost_charge,
        )
        create_option.save()

        messages.success(request, "Created Successfully.")
        return redirect("manager_auto_faucet")
    return redirect("manager_auto_faucet")

 # Boost Options Delete
@staff_member_required(login_url='error500')
def manager_auto_faucet_boost_delete(request, uid):
    if request.method == 'POST':
        pi = Auto_faucet_boost.objects.get(pk = uid)
        pi.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_auto_faucet")
    return redirect("error500")