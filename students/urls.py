from django.urls import path
from . import views


from django.urls import path
from . import views

from django.contrib.auth import views as auth_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.student_list, name='student_list'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('add/', views.add_student, name='add_student'),

    path('edit/<int:id>/', views.edit_student, name='edit_student'),

    path('delete/<int:id>/', views.delete_student, name='delete_student'),

    path('teachers/', views.teacher_list, name='teacher_list'),

    path('teachers/add/', views.add_teacher, name='add_teacher'),

    path('teachers/edit/<int:id>/', views.edit_teacher, name='edit_teacher'),

    path('teachers/delete/<int:id>/', views.delete_teacher, name='delete_teacher'),

    path('detail/<int:id>/', views.student_detail, name='student_detail'),

    path('teachers/detail/<int:id>/', views.teacher_detail, name='teacher_detail'),

    path('login/', auth_views.LoginView.as_view(template_name='students/login.html'), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('login/', auth_views.LoginView.as_view(template_name='students/login.html',redirect_authenticated_user=True), name='login'),

    path('change-password/', auth_views.PasswordChangeView.as_view(template_name='students/change_password.html',success_url='/dashboard/'), name='change_password'),

    path('change-password/', auth_views.PasswordChangeView.as_view(template_name='students/change_password.html',success_url='/change-password-done/'), name='change_password'),

    path('change-password-done/', auth_views.PasswordChangeDoneView.as_view(template_name='students/password_change_done.html'), name='password_change_done'),

    path('profile/', views.profile, name='profile'),

    path('register/', views.register_view, name='register'),
]