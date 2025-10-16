from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from .forms import PayslipForm
from .models import Payslip


@login_required
@user_passes_test(lambda u: u.is_superuser)
def payroll_view(request):
    if request.method == 'POST':
        form = PayslipForm(request.POST)
        if form.is_valid():
            payslip = form.save()
            return redirect('payslip_detail', pk=payslip.pk)
    else:
        form = PayslipForm()
    return render(request, 'payroll/form.html', {'form': form})


@login_required
@user_passes_test(lambda u: u.is_superuser)
def payslip_detail_view(request, pk: int):
    payslip = get_object_or_404(Payslip, pk=pk)
    return render(request, 'payroll/template_corporate_exact.html', {'payslip': payslip})


