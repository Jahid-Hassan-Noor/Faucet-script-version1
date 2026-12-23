from django import forms
# from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.fields import ReCaptchaField
from captcha.fields import CaptchaField

class CaptchaVerify(forms.Form):
    captcha = ReCaptchaField()

class CaptchaVerify2(forms.Form):
    captcha2 = CaptchaField()