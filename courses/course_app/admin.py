from django.contrib import admin
from .models import UserProfile, Course, Lesson, Assignment, Exam, Question, Certificate, Review

# Регистрируем модели
admin.site.register(UserProfile)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Assignment)
admin.site.register(Exam)
admin.site.register(Question)
admin.site.register(Certificate)
admin.site.register(Review)
