from django.shortcuts import redirect, render, get_object_or_404
from .forms import StudentForm
from .models import Student

# Create your views here.
def home(request):
     return render(request,'student_info/index.html')

def add_student(request):
     
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('all_student')
    else:
        form = StudentForm()

    return render(request, 'student_info/add_student.html', {'form': form})
def all_student(request):
     students = Student.objects.all()
     context = {
         'data': students
     }
     return render(request,'student_info/all_student.html', context)

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()

    return redirect('all_student')

def edit_student(request, student_id):
        student = get_object_or_404(Student, id=student_id)

        if request.method == 'POST':
            form = StudentForm(request.POST, request.FILES, instance=student)

            if form.is_valid():
                form.save()
                return redirect('all_student')
        else:
            form = StudentForm(instance=student)
        return render(request, 'student_info/edit_student.html', {'form': form})
def view_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    return render(request, 'student_info/view.html', {'student': student})
