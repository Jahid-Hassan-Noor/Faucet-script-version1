from django import forms
from captcha.fields import ReCaptchaV2Checkbox, ReCaptchaField

class CaptchaVerify(forms.Form):
    captcha = ReCaptchaField()