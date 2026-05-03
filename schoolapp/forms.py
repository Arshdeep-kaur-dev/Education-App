from django import forms
from schoolapp.models import studentregistration

class studentregistrationform(forms.ModelForm):
    class Meta:
        model = studentregistration
        fields = '__all__'