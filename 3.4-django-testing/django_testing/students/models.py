from django.db import models


class Student(models.Model):

    name = models.TextField()

    birth_date = models.DateField(
        null=True,
    )


class Course(models.Model):

    name = models.TextField()

    students = models.ManyToManyField(
        Student,
        blank=True,
    )
    def clean(self):
        max_students = getattr(settings, 'MAX_STUDENTS_PER_COURSE', 20)
        if self.students.count() > max_students:
            raise ValidationError(
                f'Максимальное число студентов на курсе — {max_students}.'
            )
