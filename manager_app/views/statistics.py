from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from user_app.models import *
from datetime import date, timedelta
from django.db.models import Q
from django.contrib import messages


@staff_member_required(login_url='error500')
def manager_statistics(request):

    # Defining dates
    var_day = timedelta(days=1)
    var_week = timedelta(days=7)
    today = date.today()
    this_month = today.month
    last_month = today.month - 1
    this_year = today.year
    yesterday = today - var_day
    day1_ago = 'Yesterday'
    day2_ago = today - var_day*2
    day3_ago = today - var_day*3
    day4_ago = today - var_day*4
    day5_ago = today - var_day*5
    day6_ago = today - var_day*6
    this_week_start = today - (var_week - var_day)
    last_week_start = today - (var_week*2 - var_day)
    last_week_end = today - (var_week)

    # This week data labels
    this_week_days = [day1_ago, day2_ago.strftime("%d %b"), day3_ago.strftime("%d %b"), day4_ago.strftime("%d %b"), day5_ago.strftime("%d %b"), day6_ago.strftime("%d %b"),]
    this_week_days.reverse()

    # Yesterday data 
    yesterday_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = yesterday)))
    yesterday_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = yesterday)))
    yesterday_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = yesterday)))
    yesterday_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = yesterday)))
    yesterday_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = yesterday)))
    
    # 2 days ago data 
    day2_ago_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = day2_ago)))
    day2_ago_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = day2_ago)))
    day2_ago_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = day2_ago)))
    day2_ago_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = day2_ago)))
    day2_ago_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = day2_ago)))
    
    # 3 days ago data 
    day3_ago_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = day3_ago)))
    day3_ago_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = day3_ago)))
    day3_ago_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = day3_ago)))
    day3_ago_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = day3_ago)))
    day3_ago_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = day3_ago)))
    
    # 4 days ago data 
    day4_ago_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = day4_ago)))
    day4_ago_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = day4_ago)))
    day4_ago_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = day4_ago)))
    day4_ago_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = day4_ago)))
    day4_ago_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = day4_ago)))
    
    # 5 days ago data 
    day5_ago_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = day5_ago)))
    day5_ago_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = day5_ago)))
    day5_ago_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = day5_ago)))
    day5_ago_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = day5_ago)))
    day5_ago_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = day5_ago)))
    
    # 6 days ago data 
    day6_ago_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date = day6_ago)))
    day6_ago_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date = day6_ago)))
    day6_ago_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date = day6_ago)))
    day6_ago_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date = day6_ago)))
    day6_ago_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date = day6_ago)))
    
    # This week data 
    this_week_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date__range = [this_week_start, yesterday])))
    this_week_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date__range = [this_week_start, yesterday])))
    this_week_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date__range = [this_week_start, yesterday])))
    this_week_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date__range = [this_week_start, yesterday])))
    this_week_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date__range = [this_week_start, yesterday])))
    
    # Last week data 
    last_week_faucet_data = len(list(Faucet_history.objects.filter( faucet_claim_time__date__range = [last_week_start, last_week_end])))
    last_week_ptc_data = len(list(Ptc_history.objects.filter( ptc_claim_time__date__range = [last_week_start, last_week_end])))
    last_week_rps_data = len(list(Rps_history.objects.filter( rps_claim_time__date__range = [last_week_start, last_week_end])))
    last_week_shortlink_data = len(list(Shortlink_history.objects.filter( shortlink_claim_time__date__range = [last_week_start, last_week_end])))
    last_week_offerwall_data = len(list(Offerwall_history.objects.filter( offerwall_claim_time__date__range = [last_week_start, last_week_end])))

    # This Month data 
    this_month_faucet_data = len(list(Faucet_history.objects.filter( Q(faucet_claim_time__year = this_year) & Q(faucet_claim_time__month = this_month) )))
    this_month_ptc_data = len(list(Ptc_history.objects.filter( Q(ptc_claim_time__year = this_year) & Q(ptc_claim_time__month = this_month) )))
    this_month_rps_data = len(list(Rps_history.objects.filter( Q(rps_claim_time__year = this_year) & Q(rps_claim_time__month = this_month) )))
    this_month_shortlink_data = len(list(Shortlink_history.objects.filter( Q(shortlink_claim_time__year = this_year) & Q(shortlink_claim_time__month = this_month) )))
    this_month_offerwall_data = len(list(Offerwall_history.objects.filter( Q(offerwall_claim_time__year = this_year) & Q(offerwall_claim_time__month = this_month) )))

    # This Month data 
    last_month_faucet_data = len(list(Faucet_history.objects.filter( Q(faucet_claim_time__year = this_year) & Q(faucet_claim_time__month = last_month) )))
    last_month_ptc_data = len(list(Ptc_history.objects.filter( Q(ptc_claim_time__year = this_year) & Q(ptc_claim_time__month = last_month) )))
    last_month_rps_data = len(list(Rps_history.objects.filter( Q(rps_claim_time__year = this_year) & Q(rps_claim_time__month = last_month) )))
    last_month_shortlink_data = len(list(Shortlink_history.objects.filter( Q(shortlink_claim_time__year = this_year) & Q(shortlink_claim_time__month = last_month) )))
    last_month_offerwall_data = len(list(Offerwall_history.objects.filter( Q(offerwall_claim_time__year = this_year) & Q(offerwall_claim_time__month = last_month) )))


    context = { 
            'this_week_days' : this_week_days,
            'yesterday_faucet_data' : yesterday_faucet_data,
            'yesterday_ptc_data' : yesterday_ptc_data,
            'yesterday_rps_data' : yesterday_rps_data,
            'yesterday_shortlink_data' : yesterday_shortlink_data,
            'yesterday_offerwall_data' : yesterday_offerwall_data,
            'day2_ago_faucet_data' : day2_ago_faucet_data,
            'day2_ago_ptc_data' : day2_ago_ptc_data,
            'day2_ago_rps_data' : day2_ago_rps_data,
            'day2_ago_shortlink_data' : day2_ago_shortlink_data,
            'day2_ago_offerwall_data' : day2_ago_offerwall_data,
            'day3_ago_faucet_data' : day3_ago_faucet_data,
            'day3_ago_ptc_data' : day3_ago_ptc_data,
            'day3_ago_rps_data' : day3_ago_rps_data,
            'day3_ago_shortlink_data' : day3_ago_shortlink_data,
            'day3_ago_offerwall_data' : day3_ago_offerwall_data,
            'day4_ago_faucet_data' : day4_ago_faucet_data,
            'day4_ago_ptc_data' : day4_ago_ptc_data,
            'day4_ago_rps_data' : day4_ago_rps_data,
            'day4_ago_shortlink_data' : day4_ago_shortlink_data,
            'day4_ago_offerwall_data' : day4_ago_offerwall_data,
            'day5_ago_faucet_data' : day5_ago_faucet_data,
            'day5_ago_ptc_data' : day5_ago_ptc_data,
            'day5_ago_rps_data' : day5_ago_rps_data,
            'day5_ago_shortlink_data' : day5_ago_shortlink_data,
            'day5_ago_offerwall_data' : day5_ago_offerwall_data,
            'day6_ago_faucet_data' : day6_ago_faucet_data,
            'day6_ago_ptc_data' : day6_ago_ptc_data,
            'day6_ago_rps_data' : day6_ago_rps_data,
            'day6_ago_shortlink_data' : day6_ago_shortlink_data,
            'day6_ago_offerwall_data' : day6_ago_offerwall_data,
            'this_week_faucet_data' : this_week_faucet_data,
            'this_week_ptc_data' : this_week_ptc_data,
            'this_week_rps_data' : this_week_rps_data,
            'this_week_shortlink_data' : this_week_shortlink_data,
            'this_week_offerwall_data' : this_week_offerwall_data,
            'last_week_faucet_data' : last_week_faucet_data,
            'last_week_ptc_data' : last_week_ptc_data,
            'last_week_rps_data' : last_week_rps_data,
            'last_week_shortlink_data' : last_week_shortlink_data,
            'last_week_offerwall_data' : last_week_offerwall_data,
            'this_month_faucet_data' : this_month_faucet_data,
            'this_month_ptc_data' : this_month_ptc_data,
            'this_month_rps_data' : this_month_rps_data,
            'this_month_shortlink_data' : this_month_shortlink_data,
            'this_month_offerwall_data' : this_month_offerwall_data,
            'last_month_faucet_data' : last_month_faucet_data,
            'last_month_ptc_data' : last_month_ptc_data,
            'last_month_rps_data' : last_month_rps_data,
            'last_month_shortlink_data' : last_month_shortlink_data,
            'last_month_offerwall_data' : last_month_offerwall_data,
        }
    
    if request.method == 'POST':
            # This Month data 
        past_faucet_data = Faucet_history.objects.filter( ~Q(faucet_claim_time__month = last_month) & ~Q(faucet_claim_time__month = this_month) )
        past_ptc_data = Ptc_history.objects.filter( ~Q(ptc_claim_time__month = last_month) & ~Q(ptc_claim_time__month = this_month) )
        past_rps_data = Rps_history.objects.filter( ~Q(rps_claim_time__month = last_month) & ~Q(rps_claim_time__month = this_month) )
        past_shortlink_data = Shortlink_history.objects.filter( ~Q(shortlink_claim_time__month = last_month) & ~Q(shortlink_claim_time__month = this_month) )
        past_shortlink_hash_data = Shortlink_hash.objects.filter( ~Q(shortlink_start_time__date = today) )
        past_offerwall_data = Offerwall_history.objects.filter( ~Q(offerwall_claim_time__month = last_month) & ~Q(offerwall_claim_time__month = this_month) )

        if past_faucet_data is not None:
            for u in past_faucet_data:
                uid = u.uid
                log = Faucet_history.objects.get(uid = uid)
                log.delete()
            
        if past_ptc_data is not None:
            for u in past_ptc_data:
                uid = u.uid
                log = Ptc_history.objects.get(uid = uid)
                log.delete()
                
        if past_rps_data is not None:
            for u in past_rps_data:
                uid = u.uid
                log = Rps_history.objects.get(uid = uid)
                log.delete()
                
        if past_shortlink_data is not None:
            for u in past_shortlink_data:
                uid = u.uid
                log = Shortlink_history.objects.get(uid = uid)
                log.delete()
                
        if past_shortlink_hash_data is not None:
            for u in past_shortlink_hash_data:
                uid = u.uid
                log = Shortlink_hash.objects.get(uid = uid)
                log.delete()
                
        if past_offerwall_data is not None:
            for u in past_offerwall_data:
                uid = u.uid
                log = Offerwall_history.objects.get(uid = uid)
                log.delete()

        messages.success(request, "All Past Histories Deleted Successfully.")
        return redirect("manager_statistics")
                
    return render(request , "manager/statistics.html", context)

