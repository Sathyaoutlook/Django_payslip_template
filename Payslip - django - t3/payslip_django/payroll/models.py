from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    employee_id = models.CharField(max_length=50, unique=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.employee_id})"


class Payslip(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payslips')
    date = models.DateField()
    base_salary = models.DecimalField(max_digits=12, decimal_places=2)
    total_salary = models.DecimalField(max_digits=12, decimal_places=2)
    work_days = models.PositiveIntegerField()
    attendance = models.PositiveIntegerField()
    absence = models.PositiveIntegerField()
    bonus = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    penalty = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self) -> str:
        return f"Payslip {self.employee} - {self.date}"


