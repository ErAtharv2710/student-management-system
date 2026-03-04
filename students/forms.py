from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['full_name', 'email', 'phone', 'course', 'date_of_admission']

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        # convert phone to string
        phone = str(phone)

        # check only digits
        if not phone.isdigit():
            raise forms.ValidationError("Phone number must contain only digits")

        # check length
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be exactly 10 digits")

        return phone