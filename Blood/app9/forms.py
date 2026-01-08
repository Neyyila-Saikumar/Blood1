from django import forms

from .models import Blood_donors,Blood_request


class Donor_form(forms.ModelForm):
    class Meta:
        model = Blood_donors
        fields = '__all__'

class Request_form(forms.ModelForm):
    class Meta:
        model = Blood_request
        fields = '__all__'