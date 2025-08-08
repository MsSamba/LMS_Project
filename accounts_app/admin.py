from django.contrib import admin
from .models import User, Course, Enrollment, CourseMaterial, Assignment, Submission
from django.contrib.auth.admin import UserAdmin

admin.site.register(User, UserAdmin)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(CourseMaterial)
admin.site.register(Assignment)
admin.site.register(Submission)
