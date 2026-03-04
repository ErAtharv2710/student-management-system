from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student
from .forms import StudentForm


# Display Student List + Search
def student_list(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(full_name__icontains=query)
    else:
        students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, 'students/student_list.html', context)


# Add Student
@login_required
def student_add(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Student added successfully")
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'form': form})


# Edit Student
@login_required
def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully")
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'form': form})


# Delete Student
@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully")
        return redirect('student_list')


    return render(request, 'students/student_confirm_delete.html', {'student': student})



