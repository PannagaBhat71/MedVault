from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import PatientProfile, BLOOD_GROUP_CHOICES


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False)
    full_name = forms.CharField(max_length=120, required=False)
    age = forms.IntegerField(min_value=1, max_value=130, required=False)
    blood_group = forms.ChoiceField(choices=BLOOD_GROUP_CHOICES, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get('email', '')
        if commit:
            user.save()
            full_name = self.cleaned_data.get('full_name')
            age = self.cleaned_data.get('age')
            blood_group = self.cleaned_data.get('blood_group')
            if full_name and age and blood_group:
                PatientProfile.objects.update_or_create(
                    user=user,
                    defaults={
                        'full_name': full_name,
                        'age': age,
                        'blood_group': blood_group,
                    },
                )
        return user


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ['full_name', 'age', 'blood_group']

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 130:
            raise forms.ValidationError("Please enter a valid age between 1 and 130.")
        return age
        