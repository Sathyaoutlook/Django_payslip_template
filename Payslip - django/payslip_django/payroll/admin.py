from django.contrib import admin
from .models import Employee, Payslip


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'employee_id')
    search_fields = ('name', 'employee_id', 'role')


@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ('employee', 'date', 'base_salary', 'total_salary')
    list_filter = ('date',)
    search_fields = ('employee__name', 'employee__employee_id')


