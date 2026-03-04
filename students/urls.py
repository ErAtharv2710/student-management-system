from django.urls import path,include
from .import views
urlpatterns = [
    path('student/',views.student_list,name='student_list'),
    path('student/add/',views.student_add,name='student_add'),
    path('student/delete/',views.student_delete,name='student_delete'),
    path('student/edit/',views.student_edit,name='student_edit'),

]
