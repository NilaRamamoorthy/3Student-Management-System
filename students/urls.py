from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('', views.StudentListView.as_view(), name='student_list'),  # root URL,
    path('student/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('student/add/', views.StudentCreateView.as_view(), name='student_add'),
    path('student/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student_edit'),
    path('student/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),

    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('course/add/', views.CourseCreateView.as_view(), name='course_add'),
    path('course/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course_edit'),
    path('course/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course_delete'),

    path('enroll/', views.enroll_student, name='enroll_student'),
]
