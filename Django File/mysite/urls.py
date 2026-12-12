from django.contrib import admin
from django.urls import path
from students.views import home, add_student, view_students,delete_student



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('add-student/', add_student, name='add_student'),
    path('delete-student/<int:student_id>/', delete_student, name='delete_student'),
    path('view-student/',view_students, name='view_students')
]

