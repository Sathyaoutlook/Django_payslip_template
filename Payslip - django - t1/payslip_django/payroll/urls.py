from django.urls import path
from . import views

urlpatterns = [
    path('payroll/', views.payroll_view, name='payroll'),
    path('payslip/<int:pk>/', views.payslip_detail_view, name='payslip_detail'),
]


