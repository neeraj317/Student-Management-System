from django import forms
from .models import Student
from .models import Student, Teacher
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm




class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'
class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher
        fields = '__all__'

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

        

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']