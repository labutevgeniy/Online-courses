from django.db import models
from django.utils import timezone


class User(models.Model):
    '''Модель таблицы учеников'''
    name = models.CharField(max_length=100)
    phone = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Пользователи"
        verbose_name_plural = "Пользователи"
        ordering = ['name']


class Instructor(models.Model):
    '''Модель таблицы преподавателей'''
    name = models.CharField(max_length=100)
    phone = models.IntegerField()
    instructor_courses = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Преподаватели"
        verbose_name_plural = "Преподаватели"
        ordering = ['name']


class Course(models.Model):
    '''Модель таблицы курсов'''
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    instructor_course = models.ForeignKey(Instructor, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Курсы'
        verbose_name_plural = 'Курсы'
        ordering = ['title']


class Module(models.Model):
    '''Модель таблицы модуль курса'''
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    course = models.ForeignKey('Course', on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Модули"
        verbose_name_plural = "Модули"
        ordering = ['title']


class Material(models.Model):
    '''Модель таблицы материала курсов'''
    title = models.CharField(max_length=100)
    type = models.CharField(max_length=5, help_text='video, text, PDF')
    content = models.TextField(blank=True)
    module = models.ForeignKey('Module', on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Материалы"
        verbose_name_plural = "Материалы"
        ordering = ['title']


class Enrollment(models.Model):
    '''Модель таблицы зачисление пользователей на курс'''
    user = models.ForeignKey('User', on_delete=models.SET_NULL, null=True)
    course = models.ForeignKey('Course', on_delete=models.SET_NULL, null=True)
    erollment_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=9, help_text='active, completed, canceled')

    def __str__(self):
        return (f'Пользователь {self.user} зачислен на курс {self.course}')

    class Meta:
        verbose_name = "Зачисление пользователей на курс"
        verbose_name_plural = "Зачисление пользователей на курс"
        ordering = ['user']


class UserProgress(models.Model):
    '''Модель таблицы прогресса обучения пользователей'''
    user = models.ForeignKey('User', on_delete=models.SET_NULL, null=True)
    module = models.ForeignKey('Module', on_delete=models.SET_NULL, null=True)
    progress = models.IntegerField(help_text='от 1 до 100')
    last_updated = models.DateTimeField()

    def __str__(self):
        return f"{self.user}"

    class Meta:
        verbose_name = "Прогресс обучения пользователей"
        verbose_name_plural = "Прогресс обучения пользователей"
        ordering = ['user']


