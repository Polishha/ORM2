from django.shortcuts import render
from .models import Student, Teacher

def students_list(request):
    students = Student.objects.all().prefetch_related('teachers')
    return render(request, 'school/students_list.html', {'students': students})

def teachers_list(request):
    teachers = Teacher.objects.all().prefetch_related('students')
    return render(request, 'school/teachers_list.html', {'teachers': teachers})

def student_detail(request, student_id):
    student = Student.objects.prefetch_related('teachers').get(id=student_id)
    return render(request, 'school/student_detail.html', {'student': student})


def home(request):
    return render(request, 'school/home.html')

