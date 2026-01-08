from django import forms
from .models import Student

class Registration(forms.Form):
    class Meta:
        model = Student
        fields = ['name','age','phno']

    def clean_name(self):
        name = self.cleaned_data['name']
        if name.isalpha() and len(name) <= 10:
            raise forms.ValidationError("Name should contain letters")
        return name

    def clean_age(self):
        age = self.cleaned_data['age']
        if age.isdigit():
            raise forms.ValidationError("age should be contain digits")
        return age

    def clean_phno(self):
        phno = self.cleaned_data['phno']
        if len(phno) <= 10 and phno.isdigit():
            raise forms.ValidationError("phone number should be contain digits and shoud be 10 digits")
        return phno

    def save(self):
        pass
