from django.db import models
from core.models import core_model


# Create your models here.

class Share(core_model):
    share_owner = models.CharField(max_length=100)
    share_bought_at = models.DateTimeField(auto_now_add=True)
    last_share_claimed = models.DateField(editable = True,null=True , blank=True)
    shares_left = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.uid}"

class Faucet_history(core_model):
    user_uid = models.CharField(max_length=100)
    user = models.CharField(max_length=100 , null=True , blank=True)
    faucet_claim_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"


class Shortlink_hash(core_model):
    user_uid = models.CharField(max_length=100)
    shortlink_uid = models.CharField(max_length=100)
    hash = models.CharField(max_length=100)
    shortlink_start_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hash}"

class Shortlink_history(core_model):
    user_uid = models.CharField(max_length=100)
    shortlink_uid = models.CharField(max_length=100)
    shortlink_claim_time = models.DateTimeField(auto_now_add=True)
    claims_left = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.uid}"

class Rps_history(core_model):
    user_uid = models.CharField(max_length=100)
    rps_claim_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"

class Offerwall_history(core_model):
    username = models.CharField(max_length=100)
    offerwall_name = models.CharField(max_length=100)
    other_details = models.CharField(max_length=100)
    offerwall_claim_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"
    
class Ptc_ad(core_model):
    user_uid = models.CharField(max_length=100)
    ad_type = models.CharField(max_length=100, default="iframe")
    ptc_title = models.CharField(max_length=100, default="PTC Title")
    ptc_link = models.CharField(max_length=100, default="Paste here the url. For example https://claimcrypto.cc")
    ptc_description = models.CharField(max_length=300 , null=True , blank=True)
    ptc_option_name = models.CharField(max_length=100 , null=True , blank=True)
    token_reward = models.IntegerField(default=0)
    seconds_to_watch = models.IntegerField(default=30)
    total_views = models.IntegerField(default=0)
    total_cost = models.IntegerField(default=0)
    ptc_views_left = models.IntegerField(default=0)
    is_approved = models.BooleanField(default = False)

    def __str__(self):
        return f"{self.ptc_title}"
    
class Ptc_history(core_model):
    user_uid = models.CharField(max_length=100)
    ptc_uid = models.CharField(max_length=100)
    ptc_type = models.CharField(max_length=100, default="iframe", null=True , blank=True)
    status = models.CharField(max_length=100, default="pending", null=True , blank=True)
    ptc_claim_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"
    
# class Ptc_hold(core_model):
#     user_uid = models.CharField(max_length=100)
#     username = models.CharField(max_length=100)
#     ptc_uid = models.CharField(max_length=100)
#     source = models.CharField(max_length=100)
#     user_ip = models.CharField(max_length=100)
#     ptc_claim_time = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.uid}"
    
class Micro_task(core_model):
    user_uid = models.CharField(max_length=100)
    username = models.CharField(max_length=100, null=True , blank=True, default="Soul")
    mt_title = models.CharField(max_length=100, default="PTC Title")
    mt_link = models.CharField(max_length=100, default="Paste here the url. For example https://claimcrypto.cc")
    mt_description = models.TextField(default="Describe how to complete the task.")
    mt_option_name = models.CharField(max_length=100 , null=True , blank=True)
    token_reward = models.IntegerField(default=0)
    repeat_in = models.IntegerField(default=0)
    steps = models.IntegerField(default=0)
    total_views = models.IntegerField(default=0)
    total_cost = models.IntegerField(default=0)
    views_left = models.IntegerField(default=0)
    extra_tokens_per_step = models.IntegerField(default=0)
    exp_per_step = models.IntegerField(default=0)
    total_submissions = models.IntegerField(default=0)
    rejected_submissions = models.IntegerField(default=0)
    accepted_submissions = models.IntegerField(default=0)
    image_proof = models.BooleanField(default = False)
    is_approved = models.BooleanField(default = False)

    def __str__(self):
        return f"{self.mt_title}"
    
class MT_submission(core_model):
    user_uid = models.CharField(max_length=100)
    username = models.CharField(max_length=100, default="Soul")
    mt_uid = models.CharField(max_length=100)
    text_proof = models.TextField(default="Enter the proof that required for the task.")
    image_proof = models.ImageField(upload_to ='mt_proofs/')
    is_approved = models.BooleanField(default = False)
    rejected = models.BooleanField(default = False)
    # rejection_reason = models.TextField(default="Reason why task submission is rejected.")
    submission_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"
    
class MT_history(core_model):
    user_uid = models.CharField(max_length=100)
    mt_uid = models.CharField(max_length=100)
    mt_claim_time = models.DateTimeField(auto_now_add=True, editable = True)

    def __str__(self):
        return f"{self.uid}"

class Lottery_history(core_model):
    winner_username = models.CharField(max_length=100)
    winning_number = models.IntegerField(default=0)
    winner_reward = models.IntegerField(default=0)
    position = models.CharField(max_length=100)
    lottery_draw_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uid}"


class Lottery_ticket(models.Model):
    username = models.CharField(max_length=100)
    lucky_number = models.IntegerField(default=0)
    ticket_bought_time = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.lucky_number}"

class Invalid_faucet_claim(models.Model):
    username = models.CharField(max_length=100)
    claim_time = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.username}"
