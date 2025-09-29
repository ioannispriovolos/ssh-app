from django import forms

class SSHCommandForm(forms.Form):
    host = forms.GenericIPAddressField()
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    command = forms.CharField(widget=forms.Textarea)
