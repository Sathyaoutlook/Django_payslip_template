from django import forms
from .models import Employee, Payslip


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'role', 'employee_id']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'role': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'employee_id': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
        }


class PayslipForm(forms.ModelForm):
    # Employee typed manually; accept either employee_id or name
    employee = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}))

    class Meta:
        model = Payslip
        # exclude model's FK from Meta fields; we will assign it in save()
        fields = ['date', 'base_salary', 'total_salary', 'work_days', 'attendance', 'absence', 'bonus', 'penalty']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'base_salary': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'total_salary': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'work_days': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'attendance': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'absence': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'bonus': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
            'penalty': forms.TextInput(attrs={'class': 'form-control inputField w-75 border-1 border-dark bg-transparent'}),
        }

    def save(self, commit: bool = True):
        typed_employee = self.cleaned_data.get('employee', '').strip()
        payslip: Payslip = super().save(commit=False)
        employee_obj = None
        if typed_employee:
            # Try to resolve by employee_id first
            employee_obj = Employee.objects.filter(employee_id=typed_employee).first()
            if employee_obj is None:
                # Fallback: resolve by exact name
                employee_obj = Employee.objects.filter(name=typed_employee).first()
        if employee_obj is None:
            # As a last resort, create a placeholder employee with this identifier as employee_id and name
            employee_obj = Employee.objects.create(name=typed_employee or 'Unknown', role='', employee_id=typed_employee or 'N/A')
        payslip.employee = employee_obj
        if commit:
            payslip.save()
        return payslip


