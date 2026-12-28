
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.contrib.auth.decorators import login_required

from .models import Student, Teacher
from .forms import StudentForm, TeacherForm, UserProfileForm


from .forms import RegisterForm



# DASHBOARD
@login_required
def dashboard(request):

    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()

    total_courses = Student.objects.values(
        'course'
    ).distinct().count()

    recent_students = Student.objects.order_by('-id')[:5]

    course_data = Student.objects.values(
        'course'
    ).annotate(
        total=Count('id')
    ).order_by('course')

    monthly_data = Student.objects.annotate(
        month=TruncMonth('created_at')
    ).values(
        'month'
    ).annotate(
        total=Count('id')
    ).order_by('month')

    username = request.user.username

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,
        'recent_students': recent_students,
        'course_data': course_data,
        'monthly_data': monthly_data,
        'username': username,
    }

    return render(request, 'students/dashboard.html', context)



# STUDENT LIST
@login_required
def student_list(request):

    query = request.GET.get('q', '')

    students = Student.objects.all().order_by('-id')

    if query:
        students = students.filter(name__icontains=query)

    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'students/student_list.html', {
        'students': page_obj,
        'page_obj': page_obj,
        'query': query,
    })



# ADD STUDENT
@login_required
def add_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {
        'form': form
    })



# EDIT STUDENT
@login_required
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/edit_student.html', {
        'form': form,
        'student': student,
    })



# DELETE STUDENT
@login_required
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')

    return redirect('student_list')



# STUDENT DETAIL
@login_required
def student_detail(request, id):

    student = get_object_or_404(Student, id=id)

    return render(request, 'students/student_detail.html', {
        'student': student
    })



# TEACHER LIST
@login_required
def teacher_list(request):

    query = request.GET.get('q', '')

    teachers = Teacher.objects.all().order_by('-id')

    if query:
        teachers = teachers.filter(name__icontains=query)

    paginator = Paginator(teachers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'students/teacher_list.html', {
        'teachers': page_obj,
        'page_obj': page_obj,
        'query': query,
    })



# ADD TEACHER
@login_required
def add_teacher(request):

    if request.method == 'POST':
        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher added successfully!')
            return redirect('teacher_list')

    else:
        form = TeacherForm()

    return render(request, 'students/add_teacher.html', {
        'form': form
    })


# EDIT TEACHER
@login_required
def edit_teacher(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)

        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher updated successfully!')
            return redirect('teacher_list')

    else:
        form = TeacherForm(instance=teacher)

    return render(request, 'students/edit_teacher.html', {
        'form': form,
        'teacher': teacher,
    })



# DELETE TEACHER
@login_required
def delete_teacher(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted successfully!')

    return redirect('teacher_list')



# TEACHER DETAIL
@login_required
def teacher_detail(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    return render(request, 'students/teacher_detail.html', {
        'teacher': teacher
    })


# PROFILE MANAGEMENT
@login_required
def profile(request):

    if request.method == 'POST':
        form = UserProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Profile updated successfully!'
            )
            return redirect('profile')

    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'students/profile.html', {
        'form': form
    })

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'students/register.html', {'form': form})