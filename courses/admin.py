from django.contrib import admin

from courses.models import *

admin.site.register(User)

admin.site.register(Course)

admin.site.register(Module)

admin.site.register(Material)

admin.site.register(UserProgress)

admin.site.register(Instructor)

admin.site.register(Enrollment)

