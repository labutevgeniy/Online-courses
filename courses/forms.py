from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from .models import *


class AddUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddInstructorForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddCourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddModuleForm(forms.ModelForm):
    class Meta:
        model = Module
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddMaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddEnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

class AddUserProgressForm(forms.ModelForm):
    class Meta:
        model = UserProgress
        fields = '__all__'
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-input'}),
            'cat_desc': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
        }

