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

    def test_student_filters_can_be_combined(self):
        match = Student.objects.create(
            first_name="Ari", last_name="Lopez", student_id="STU-201",
            age="19", course="Computer Science", email="ari@example.com", year_level=2,
        )
        Student.objects.create(
            first_name="Bea", last_name="Ramos", student_id="STU-202",
            age="19", course="Computer Science", email="bea@example.com", year_level=3,
        )

        response = self.client.get(reverse("student_list"), {"course": "Computer Science", "year_level": "2"})

        self.assertContains(response, match.full_name)
        self.assertNotContains(response, "Bea Ramos")

    def test_teacher_filters_can_be_combined(self):
        match = Teacher.objects.create(
            first_name="Ivy", last_name="Diaz", teacher_id="TCH-201",
            department="Engineering", specialization="Robotics", email="ivy@example.com",
        )
        Teacher.objects.create(
            first_name="Jon", last_name="Tan", teacher_id="TCH-202",
            department="Engineering", specialization="Programming", email="jon@example.com",
        )

        response = self.client.get(
            reverse("teacher_list"), {"department": "Engineering", "specialization": "Robotics"}
        )

        self.assertContains(response, match.full_name)
        self.assertNotContains(response, "Jon Tan")
