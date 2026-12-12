from django.shortcuts import render, redirect
from .models import Student


def home(request):
    total_students = Student.objects.count()

    return render(
        request,
        'home.html',
        {'total_students': total_students}
    )


def add_student(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        student_class = request.POST.get('student_class', '').strip()

        if first_name and last_name and student_class:

            Student.objects.create(
                first_name=first_name,
                last_name=last_name,
                student_class=student_class
            )

            return redirect('view_students')

    return render(request, 'add_student.html')


def view_students(request):
    students = Student.objects.all().order_by('first_name')

    return render(
        request,
        'view_students.html',
        {'students': students}
    )

def delete_student(request, student_id):
    student = Student.objects.get(id=student_id)
    student.delete()

    return redirect('view_students')