from django.core.validators import MinLengthValidator
from django.db import models


class PersonNameMixin(models.Model):
    first_name = models.CharField(
        max_length=50,
        validators=[MinLengthValidator(2, "First name must contain at least 2 characters.")],
    )
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50)

    class Meta:
        abstract = True

    @property
    def full_name(self):
        return " ".join(part for part in [self.first_name, self.middle_name, self.last_name] if part)


class Student(PersonNameMixin):
    YEAR_LEVEL_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
        (4, "4th Year"),
    ]

    student_id = models.CharField(default="22-SN-0000", max_length=20, unique=True)
    age = models.CharField(max_length=3)
    course = models.CharField(max_length=100)
    email = models.EmailField(default="example@email.com", unique=True)
    year_level = models.PositiveSmallIntegerField(choices=YEAR_LEVEL_CHOICES, default=1)

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"


class Teacher(PersonNameMixin):
    teacher_id = models.CharField(default="22-TC-0000", max_length=20, unique=True)
    department = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    email = models.EmailField(default="example@teacher.com", unique=True)

    def __str__(self):
        return f"{self.teacher_id} - {self.full_name}"
