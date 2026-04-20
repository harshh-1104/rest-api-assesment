from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.title

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    courses = models.ManyToManyField(Course, related_name='students', blank=True)

    def __str__(self):
        return self.name
