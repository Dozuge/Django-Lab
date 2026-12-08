from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


def portal_home(request):
    return render(request, "portal_home.html")


def student_list(request):
    students = Student.objects.order_by("last_name", "first_name")
    return render(request, "student_list.html", {"students": students})


def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student_form.html", {"form": form, "title": "Add student"})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student_form.html", {"form": form, "title": "Edit student"})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")
    return render(request, "student_confirmation.html", {"student": student})


def teacher_list(request):
    teachers = Teacher.objects.order_by("last_name", "first_name")
    return render(request, "teacher_list.html", {"teachers": teachers})


def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teacher_form.html", {"form": form, "title": "Add teacher"})


def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teacher_form.html", {"form": form, "title": "Edit teacher"})


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        return redirect("teacher_list")
    return render(request, "teacher_confirmation.html", {"teacher": teacher})
