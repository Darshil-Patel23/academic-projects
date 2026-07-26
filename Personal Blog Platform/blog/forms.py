from django import forms

class RegistrationForm(forms.Form):
    name = forms.CharField( max_length=100, required=False)
    address = forms.CharField(widget = forms.Textarea)
    city = forms.CharField()
    picode = forms.IntegerField()
    phone_no = forms.CharField( max_length=10, required=False)
    