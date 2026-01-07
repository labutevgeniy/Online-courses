from django.contrib.auth import login, logout
from django.http import HttpResponseNotFound

from django.shortcuts import render, redirect
from django.views.generic import CreateView

from .forms import *
from .models import *


def main(request):
    '''Главная страница школы'''
    return render(request, 'courses/index.html')


def user(request):
    '''страница c пользователя'''
    user = User.objects.all()
    return render(request, 'courses/user.html', {'user': user})


def course(request):
    '''страница с курсами'''
    course = Course.objects.all()
    return render(request, 'courses/course.html', {'course': course})


def module(request):
    '''страница с модулями'''
    module = Module.objects.all()
    return render(request, 'courses/module.html', {'module': module})


def material(request):
    '''страница с материалами'''
    material = Material.objects.all()
    return render(request, 'courses/material.html', {'material': material})


def userprogress(request):
    '''страница прогресса пользователей'''
    userprogress = UserProgress.objects.all()
    return render(request, 'courses/userprogress.html', {'userprogress': userprogress})


def instructor(request):
    '''страница преподавалетей'''
    instructor = Instructor.objects.all()
    return render(request, 'courses/instructor.html', {'instructor': instructor})


def enrollment(request):
    '''страница записи пользователей на курсы'''
    enrollment = Enrollment.objects.all()
    return render(request, 'courses/enrollment.html', {'enrollment': enrollment})


def pageNotFound(request, exception):
    return HttpResponseNotFound('<h1>СТРАНИЦА ОТСУТСТВУЕТ</h1>')


def cr_user(request):
    return render(request, 'courses/cr/cr-user.html')


def up_user(request):
    return render(request, 'courses/up/up-user.html')


def d_user(request):
    return render(request, 'courses/d/d-user.html')


def cr_instructor(request):
    return render(request, 'courses/cr/cr-instructor.html')


def up_instructor(request):
    return render(request, 'courses/up/up-instructor.html')


def d_instructor(request):
    return render(request, 'courses/d/d-instructor.html')


def cr_course(request):
    return render(request, 'courses/cr/cr-course.html')


def up_course(request):
    return render(request, 'courses/up/up-course.html')


def d_course(request):
    return render(request, 'courses/d/d-course.html')


def cr_module(request):
    return render(request, 'courses/cr/cr-module.html')


def up_module(request):
    return render(request, 'courses/up/up-module.html')


def d_module(request):
    return render(request, 'courses/d/d-module.html')


def cr_material(request):
    return render(request, 'courses/cr/cr-material.html')


def up_material(request):
    return render(request, 'courses/up/up-material.html')


def d_material(request):
    return render(request, 'courses/d/d-material.html')


def cr_enrollment(request):
    return render(request, 'courses/cr/cr-enrollment.html')


def up_enrollment(request):
    return render(request, 'courses/up/up-enrollment.html')


def d_enrollment(request):
    return render(request, 'courses/d/d-enrollment.html')


def cr_userprogress(request):
    return render(request, 'courses/cr/cr-userprogress.html')


def up_userprogress(request):
    return render(request, 'courses/up/up-userprogress.html')


def d_userprogress(request):
    return render(request, 'courses/d/d-userprogress.html')


def cr_user(request):
    if request.method == 'POST':
        form = AddUserForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create(**form.cleaned_data)
                return redirect('user')
            except:
                form.add_error(None, 'Ошибка при добавлении статьи')
    else:
        form = AddUserForm()
    context = {
        'title': 'Добавление статьи',
        'form': form,
    }
    return render(request, 'courses/cr/cr-user.html', context)

def cr_instructor(request):
    if request.method == 'POST':
        form = AddInstructorForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create(**form.cleaned_data)
                return redirect('inctructor')
            except:
                form.add_error(None, 'Ошибка при добавлении статьи')
    else:
        form = AddInstructorForm()
    context = {
        'title': 'Добавление статьи',
        'form': form,
    }
    return render(request, 'courses/cr/cr-instructor.html', context)

def cr_course(request):
    if request.method == 'POST':
        form = AddCourseForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create(**form.cleaned_data)
                return redirect('course')
            except:
                form.add_error(None, 'Ошибка при добавлении статьи')
    else:
        form = AddCourseForm()
    context = {
        'title': 'Добавление статьи',
        'form': form,
    }
    return render(request, 'courses/cr/cr-course.html', context)
