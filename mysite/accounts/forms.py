from django import forms
from django.contrib.auth.models import User

# Cai he thong Auth cua Django: Boi vi Django co san he thong User nen lay va su dung
class Registerform(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")

        if password != confirm:
            raise forms.ValidationError("Mat khau khong khop")
        return cleaned_data