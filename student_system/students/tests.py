from django.test import TestCase
from django.urls import reverse

from .models import Student, Teacher

class DirectorySearchTests(TestCase):
    def test_student_search_matches_directory_fields(self):
        match = Student.objects.create(
            first_name="Ana", last_name="Reyes", student_id="STU-101",
            age="19", course="Computer Science", email="ana@example.com", year_level=2,
        )
        Student.objects.create(
            first_name="Ben", last_name="Cruz", student_id="STU-102",
            age="20", course="Mathematics", email="ben@example.com", year_level=3,
        )

        response = self.client.get(reverse("student_list"), {"q": "computer"})

        self.assertContains(response, match.full_name)
        self.assertNotContains(response, "Ben Cruz")

    def test_teacher_search_matches_directory_fields(self):
        match = Teacher.objects.create(
            first_name="Mia", last_name="Santos", teacher_id="TCH-101",
            department="Engineering", specialization="Robotics", email="mia@example.com",
        )
        Teacher.objects.create(
            first_name="Noel", last_name="Garcia", teacher_id="TCH-102",
            department="Arts", specialization="Music", email="noel@example.com",
        )

        response = self.client.get(reverse("teacher_list"), {"q": "robotics"})

        self.assertContains(response, match.full_name)
        self.assertNotContains(response, "Noel Garcia")
