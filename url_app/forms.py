from django import forms
from .models import urlModel
class urlForm(forms.ModelForm):
    class Meta:
        model=urlModel
        fields=['long_url']
        widgets={
            'long_url':forms.TextInput(attrs={'class':'form-control'})
        }