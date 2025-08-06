from django import forms
from .models import Employee, Department

class EmployeeForm(forms.ModelForm):
    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        empty_label="---------",
        required=True
    )

    class Meta:
        model = Employee
        fields = ['name', 'email', 'phone', 'department']
