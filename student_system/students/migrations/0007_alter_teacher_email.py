# Generated manually to add the default teacher email.

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0006_alter_teacher_teacher_id"),
    ]

    operations = [
        migrations.AlterField(
            model_name="teacher",
            name="email",
            field=models.EmailField(default="example@teacher.com", max_length=254, unique=True),
        ),
    ]
