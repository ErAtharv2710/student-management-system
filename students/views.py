from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_list')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


@login_required
def student_list(request):

    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(full_name__icontains=search)
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {'students': students})


@login_required
def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Student Added Successfully")
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {'form': form})


@login_required
def student_update(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, "Student Updated Successfully")
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {'form': form})


@login_required
def student_delete(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, "Student Deleted")
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})