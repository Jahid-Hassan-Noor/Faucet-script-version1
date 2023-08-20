from django.db import models
from core.models import core_model
from django.contrib.auth.models import User

# Create your models here.

class Wallet(core_model):
    user = models.OneToOneField(User, on_delete=models.CASCADE , related_name="wallet")
    btc = models.FloatField(max_length=11 , default=0)
    ltc = models.FloatField(max_length=11 , default=0)
    bch = models.FloatField(max_length=11 , default=0)
    doge = models.FloatField(max_length=11 , default=0)
    xrp = models.FloatField(max_length=11 , default=0)
    matic = models.FloatField(max_length=11 , default=0)
    bnb = models.FloatField(max_length=11 , default=0)
    trx = models.FloatField(max_length=11 , default=0)
    sol = models.FloatField(max_length=11 , default=0)
    eth = models.FloatField(max_length=11 , default=0)
    fey = models.FloatField(max_length=11 , default=0)
    dash = models.FloatField(max_length=11 , default=0)
    usdt = models.FloatField(max_length=11 , default=0)
    shib = models.FloatField(max_length=11 , default=0)
    busd = models.FloatField(max_length=11 , default=0)
    etc = models.FloatField(max_length=11 , default=0)
    zec = models.FloatField(max_length=11 , default=0)
    xmr = models.FloatField(max_length=11 , default=0)
    dgb = models.FloatField(max_length=11 , default=0)
    bcn = models.FloatField(max_length=11 , default=0)
    strax = models.FloatField(max_length=11 , default=0)
    waves = models.FloatField(max_length=11 , default=0)
    ada = models.FloatField(max_length=11 , default=0)
    xtz = models.FloatField(max_length=11 , default=0)
    rdd = models.FloatField(max_length=11 , default=0)
    pivx = models.FloatField(max_length=11 , default=0)
    kmd = models.FloatField(max_length=11 , default=0)
    zen = models.FloatField(max_length=11 , default=0)
    rvn = models.FloatField(max_length=11 , default=0)
    cpr = models.FloatField(max_length=11 , default=0)
    avax = models.FloatField(max_length=11 , default=0)
    uusd = models.FloatField(max_length=11 , default=0)
    xvg = models.FloatField(max_length=11 , default=0)
    algo = models.FloatField(max_length=11 , default=0)
    atom = models.FloatField(max_length=11 , default=0)
    ftm = models.FloatField(max_length=11 , default=0)
    axs = models.FloatField(max_length=11 , default=0)
    bttc = models.FloatField(max_length=11 , default=0)
    usdc = models.FloatField(max_length=11 , default=0)
    uni = models.FloatField(max_length=11 , default=0)
    link = models.FloatField(max_length=11 , default=0)
    pepe = models.FloatField(max_length=11 , default=0)
    babydoge = models.FloatField(max_length=11 , default=0)
    wbtc = models.FloatField(max_length=11 , default=0)
    ton = models.FloatField(max_length=11 , default=0)
    dai = models.FloatField(max_length=11 , default=0)
    tusd = models.FloatField(max_length=11 , default=0)
    fil = models.FloatField(max_length=11 , default=0)
    icp = models.FloatField(max_length=11 , default=0)
    aave = models.FloatField(max_length=11 , default=0)
    reth = models.FloatField(max_length=11 , default=0)
    snx = models.FloatField(max_length=11 , default=0)
    ftm = models.FloatField(max_length=11 , default=0)
    rpl = models.FloatField(max_length=11 , default=0)
    paxg = models.FloatField(max_length=11 , default=0)
    xuat = models.FloatField(max_length=11 , default=0)
    ceth = models.FloatField(max_length=11 , default=0)
    fxs = models.FloatField(max_length=11 , default=0)
    btt = models.FloatField(max_length=11 , default=0)
    flex = models.FloatField(max_length=11 , default=0)
    frxeth = models.FloatField(max_length=11 , default=0)
    ht = models.FloatField(max_length=11 , default=0)
    twt = models.FloatField(max_length=11 , default=0)
    btg = models.FloatField(max_length=11 , default=0)
    nexo = models.FloatField(max_length=11 , default=0)
    ar = models.FloatField(max_length=11 , default=0)
    cake = models.FloatField(max_length=11 , default=0)
    gno = models.FloatField(max_length=11 , default=0)
    flr = models.FloatField(max_length=11 , default=0)
    lusd = models.FloatField(max_length=11 , default=0)
    sfrxeth = models.FloatField(max_length=11 , default=0)
    mask = models.FloatField(max_length=11 , default=0)
    mx = models.FloatField(max_length=11 , default=0)
    hbtc = models.FloatField(max_length=11 , default=0)
    okt = models.FloatField(max_length=11 , default=0)
    wld = models.FloatField(max_length=11 , default=0)
    xch = models.FloatField(max_length=11 , default=0)
    ens = models.FloatField(max_length=11 , default=0)
    hnt = models.FloatField(max_length=11 , default=0)
    ilv = models.FloatField(max_length=11 , default=0)
    dcr = models.FloatField(max_length=11 , default=0)
    yfi = models.FloatField(max_length=11 , default=0)
    floki = models.FloatField(max_length=11 , default=0)
    ksm = models.FloatField(max_length=11 , default=0)
    
    
    def __str__(self):
        return self.user.username


class Manual_faucet_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    manual_faucet_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"

class Auto_faucet_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    token_cost = models.FloatField(default=0)
    currency = models.CharField(max_length=100 , null=True , blank=True)
    reward = models.FloatField(default=0)
    auto_faucet_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
    
class Short_faucet_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    short_faucet_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"


class Shortlink_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_uid = models.CharField(max_length=100 , null=True , blank=True)
    shortlink_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"

class Rps_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    rps_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"

class Offerwall_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    offerwall_uid = models.CharField(max_length=100 , null=True , blank=True)
    offerwall_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
    
class Ptc_history(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    ptc_uid = models.CharField(max_length=100 , null=True , blank=True)
    ptc_claim_time = models.DateTimeField(auto_now_add=True, null=True, blank=True )

    def __str__(self):
        return f"{self.uid}"
    
class Ptc_ad(core_model):
    user_uid = models.CharField(max_length=100 , null=True , blank=True)
    ptc_title = models.CharField(max_length=100, default="PTC Title")
    ptc_link = models.CharField(max_length=100, default="Paste here the url. For example https://claimcrypto.cc")
    ptc_description = models.CharField(max_length=300 , null=True , blank=True)
    ptc_option_name = models.CharField(max_length=100 , null=True , blank=True)
    token_reward = models.FloatField(default=0)
    seconds_to_watch = models.IntegerField(default=30)
    total_views = models.IntegerField(default=0)
    ptc_views_left = models.IntegerField(default=0)
    is_approved = models.BooleanField(default = False)


    def __str__(self):
        return f"{self.uid}"
    