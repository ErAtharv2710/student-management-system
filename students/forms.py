from django import forms
from .models import Student
import re

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

    def clean_full_name(self):
        name = self.cleaned_data['full_name']
        if any(char.isdigit() for char in name):
            raise forms.ValidationError("Name should not contain numbers")
        return name

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not re.fullmatch(r'\d{10}', phone):
            raise forms.ValidationError("Phone must be 10 digits")
        return phone