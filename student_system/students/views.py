from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


def portal_home(request):
    return render(request, "portal_home.html")


def student_list(request):
    query = request.GET.get("q", "").strip()
    course = request.GET.get("course", "").strip()
    year_level = request.GET.get("year_level", "").strip()
    students = Student.objects.order_by("last_name", "first_name")
    courses = Student.objects.order_by("course").values_list("course", flat=True).distinct()
    if query:
        students = students.filter(
            Q(first_name__icontains=query)
            | Q(middle_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(student_id__icontains=query)
            | Q(course__icontains=query)
            | Q(email__icontains=query)
        )
    if course:
        students = students.filter(course=course)
    if year_level in {str(value) for value, _ in Student.YEAR_LEVEL_CHOICES}:
        students = students.filter(year_level=year_level)
    return render(
        request,
        "student_list.html",
        {
            "students": students,
            "query": query,
            "course": course,
            "year_level": year_level,
            "courses": courses,
            "year_levels": Student.YEAR_LEVEL_CHOICES,
        },
    )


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
    query = request.GET.get("q", "").strip()
    department = request.GET.get("department", "").strip()
    specialization = request.GET.get("specialization", "").strip()
    teachers = Teacher.objects.order_by("last_name", "first_name")
    departments = Teacher.objects.order_by("department").values_list("department", flat=True).distinct()
    specializations = Teacher.objects.order_by("specialization").values_list("specialization", flat=True).distinct()
    if query:
        teachers = teachers.filter(
            Q(first_name__icontains=query)
            | Q(middle_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(teacher_id__icontains=query)
            | Q(department__icontains=query)
            | Q(specialization__icontains=query)
            | Q(email__icontains=query)
        )
    if department:
        teachers = teachers.filter(department=department)
    if specialization:
        teachers = teachers.filter(specialization=specialization)
    return render(
        request,
        "teacher_list.html",
        {
            "teachers": teachers,
            "query": query,
            "department": department,
            "specialization": specialization,
            "departments": departments,
            "specializations": specializations,
        },
    )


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
