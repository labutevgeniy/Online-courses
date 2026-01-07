from django.urls import path

from .views import *

urlpatterns = [
    path('', main, name='main'),
    path('user', user, name='user'),
    path('course', course, name='course'),
    path('module', module, name='module'),
    path('material', material, name='material'),
    path('userprogress', userprogress, name='userprogress'),
    path('instructor', instructor, name='instructor'),
    path('enrollmant', enrollment, name='enrollmant'),
    path('cr-user', cr_user, name='cr-user'),
    path('up-user', up_user, name='up-user'),
    path('d-user', d_user, name='d-user'),
    path('cr-instructor', cr_instructor, name='cr-instructor'),
    path('up-instructor', up_instructor, name='up-instructor'),
    path('d-instructor', d_instructor, name='d-instructor'),
    path('cr-course', cr_course, name='cr-course'),
    path('up-course', up_course, name='up-course'),
    path('d-course', d_course, name='d-course'),
    path('cr-module', cr_module, name='cr-module'),
    path('up-module', up_module, name='up-module'),
    path('d-module', d_module, name='d-module'),
    path('cr-material', cr_material, name='cr-material'),
    path('up-material', up_material, name='up-material'),
    path('d-material', d_material, name='d-material'),
    path('cr-enrollment', cr_enrollment, name='cr-enrollment'),
    path('up-enrollment', up_enrollment, name='up-enrollment'),
    path('d-enrollment', d_enrollment, name='d-enrollment'),
    path('cr-userprogress', cr_userprogress, name='cr-userprogress'),
    path('up-userprogress', up_userprogress, name='up-userprogress'),
    path('d-userprogress', d_userprogress, name='d-userprogress'),
]

