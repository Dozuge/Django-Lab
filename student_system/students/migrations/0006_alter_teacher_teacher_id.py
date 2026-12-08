# Generated manually to add the default teacher ID pattern.

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0005_teacher"),
    ]

    operations = [
        migrations.AlterField(
            model_name="teacher",
            name="teacher_id",
            field=models.CharField(default="22-TC-0000", max_length=20, unique=True),
        ),
    ]
