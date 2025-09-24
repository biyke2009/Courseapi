from django.db import models
from django.contrib.auth.models import AbstractUser


# ------------------------
# Модель Пользователя
# ------------------------
class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Студент'),
        ('teacher', 'Преподаватель'),
        ('admin', 'Администратор'),
    )

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    full_name = models.CharField(max_length=255)
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(blank=True, null=True)  # для преподавателей

    REQUIRED_FIELDS = ['email', 'full_name']

    def __str__(self):
        return f"{self.username} ({self.role})"


# ------------------------
# Модель Курса
# ------------------------
class Course(models.Model):
    LEVEL_CHOICES = (
        ('beginner', 'Начальный'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    )

    course_name = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=100)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE, limit_choices_to={'role': 'teacher'})
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name


# ------------------------
# Модель Урока
# ------------------------
class Lesson(models.Model):
    title = models.CharField(max_length=255)
    video_url = models.URLField(blank=True, null=True)
    content = models.TextField()
    course = models.ForeignKey(Course, related_name='lessons', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} ({self.course})"


# ------------------------
# Модель Задания
# ------------------------
class Assignment(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateTimeField()
    course = models.ForeignKey(Course, related_name='assignments', on_delete=models.CASCADE)
    students = models.ManyToManyField(UserProfile, related_name='assignments', blank=True, limit_choices_to={'role': 'student'})

    def __str__(self):
        return f"{self.title} ({self.course})"


# ------------------------
# Модель Экзамена
# ------------------------
class Exam(models.Model):
    title = models.CharField(max_length=255)
    course = models.ForeignKey(Course, related_name='exams', on_delete=models.CASCADE)
    passing_score = models.IntegerField()
    duration = models.DurationField()  # время (например, "1:30:00")

    def __str__(self):
        return f"{self.title} ({self.course})"


# ------------------------
# Модель Вопроса для Экзамена
# ------------------------
class Question(models.Model):
    exam = models.ForeignKey(Exam, related_name='questions', on_delete=models.CASCADE)
    text = models.TextField()
    answer = models.CharField(max_length=255)  # правильный ответ (упрощенно)

    def __str__(self):
        return f"Вопрос для {self.exam}"


# ------------------------
# Модель Сертификата
# ------------------------
class Certificate(models.Model):
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateTimeField(auto_now_add=True)
    certificate_url = models.URLField()

    def __str__(self):
        return f"Сертификат {self.student} - {self.course}"


# ------------------------
# Модель Отзыва
# ------------------------
class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    course = models.ForeignKey(Course, related_name='reviews', on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Отзыв {self.user} - {self.course}"
