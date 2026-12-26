from django.db import models
from django.utils import timezone


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    address = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def show_details(self):
        print("name:",self.name)
        print("email:",self.email)
        print("phone:",self.phone)
        print("age:",self.age)
        print("course:",self.course)
        print("address:",self.address)



class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    salary = models.IntegerField()

    def __str__(self):
        return self.name