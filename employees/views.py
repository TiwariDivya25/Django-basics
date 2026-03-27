from django.shortcuts import render
from .models import Employee
from django.http import Http404
from django.shortcuts import get_object_or_404

def employee_detail(request, pk):
    # try:
    #     employee = employee.object.get(pk=pk)
    #     print (employee)
    # except:
    #     raise Http404("Employee does not exist")
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employee_detail.html', {'employee': employee})
