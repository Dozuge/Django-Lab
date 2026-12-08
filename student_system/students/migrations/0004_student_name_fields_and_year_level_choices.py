# Generated manually to retain existing student rows during the name split.

from django.core.validators import MinLengthValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("students", "0003_student_student_id_student_year_level_and_more")]

    operations = [
        migrations.AddField(model_name="student", name="first_name", field=models.CharField(default="", max_length=50, validators=[MinLengthValidator(2, "First name must contain at least 2 characters.")]), preserve_default=False),
        migrations.AddField(model_name="student", name="last_name", field=models.CharField(default="", max_length=50), preserve_default=False),
        migrations.AddField(model_name="student", name="middle_name", field=models.CharField(blank=True, max_length=50, null=True)),
        migrations.AlterField(model_name="student", name="year_level", field=models.PositiveSmallIntegerField(choices=[(1, "1st Year"), (2, "2nd Year"), (3, "3rd Year"), (4, "4th Year")], default=1)),
        migrations.RemoveField(model_name="student", name="name"),
    ]
