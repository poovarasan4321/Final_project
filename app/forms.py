from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



class registerform(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']







# class userform(forms.ModelForm):
#     class Meta:
#         model=usermodel
#         fields='__all__'


# class registerform(forms.ModelForm):
#     class Meta:
#         model=registermodel
#         fields='__all__'