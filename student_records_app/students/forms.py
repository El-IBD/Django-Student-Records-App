from django import forms
from .models import StudentInformation

class StudentInformationForm(forms.ModelForm):
    class Meta:
        model = StudentInformation
        fields = ["first_name", "last_name", "faculty", "department", "matric_number", "email", "age"]