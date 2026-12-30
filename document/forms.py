from django import forms
from .models import MedicalDocument


class MedicalDocumentForm(forms.ModelForm):
    class Meta:
        model = MedicalDocument
        fields = ['title','category','file','document_date','is_current','notes']
        widgets = {
            'document_date': forms.DateInput(attrs={'type': 'date'}),
        }


    def clean_file(self):
        uploaded = self.cleaned_data.get('file')

        if uploaded:
            ext = uploaded.name.rsplit('.',1)[-1].lower()if '.' in uploaded.name else ''
            if ext not in {'pdf', 'png', 'jpg', 'jpeg'}:
                raise forms.ValidationError("Only PDF, PNG, and JPG files are allowed.")
            if uploaded.size > 5 * 1024 * 1024:
                raise forms.ValidationError("File size must be under 5 MB.")
        return uploaded