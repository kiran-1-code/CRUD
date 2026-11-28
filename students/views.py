from django.shortcuts import render, redirect
from .models import Student


def dashboard(request):
    return render(request, 'students/dashboard.html')


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        register_number = request.POST.get('register_number')
        department = request.POST.get('department')
        year = request.POST.get('year')
        phone_number = request.POST.get('phone_number')
        date_of_birth = request.POST.get('date_of_birth')

        Student.objects.create(
            name=name,
            register_number=register_number,
            department=department,
            year=year,
            phone_number=phone_number,
            date_of_birth=date_of_birth
        )

        return redirect('dashboard')

    return render(request, 'students/add_student.html')



def view_students(request):
    students = Student.objects.all()

    return render(
        request,
        'students/view_students.html',
        {'students': students}
    )
