from django import forms

from .models import Student, Teacher


class BootstrapModelForm(forms.ModelForm):
    """Add Bootstrap classes to every form control."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            field.widget.attrs["class"] = css_class


class StudentForm(BootstrapModelForm):
    first_name = forms.CharField(min_length=2, widget=forms.TextInput(attrs={"class": "form-control"}))

    class Meta:
        model = Student
        fields = [
            "student_id",
            "first_name",
            "middle_name",
            "last_name",
            "age",
            "course",
            "email",
            "year_level",
        ]
        widgets = {
            "age": forms.NumberInput(attrs={"min": 1, "max": 150}),
            "middle_name": forms.TextInput(attrs={"placeholder": "Optional"}),
        }


class TeacherForm(BootstrapModelForm):
    first_name = forms.CharField(min_length=2, widget=forms.TextInput(attrs={"class": "form-control"}))

    class Meta:
        model = Teacher
        fields = [
            "teacher_id",
            "first_name",
            "middle_name",
            "last_name",
            "department",
            "specialization",
            "email",
        ]
        widgets = {
            "middle_name": forms.TextInput(attrs={"placeholder": "Optional"}),
        }
