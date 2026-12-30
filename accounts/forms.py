from .models import PatientProfile
from django import forms


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ['full_name', 'age', 'blood_group']

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 130:
            raise forms.ValidationError("Please enter a valid age between 1 and 130.")
        return age
        