from django.db import models

# Create your models here.
from django.db import models


class Instructor(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    instructors = models.ManyToManyField(Instructor, related_name="courses")

    def __str__(self):
        return self.title


class Module(models.Model):
    title = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="modules")

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Lesson(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")

    def __str__(self):
        return f"{self.module.title} - {self.title}"
