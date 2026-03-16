# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: users/models.py  (TO'LIQ, YAKUNIY VERSIYA)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from datetime import date, timedelta

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('student',    "O'quvchi"),
        ('instructor', "O'qituvchi"),
        ('admin',      'Admin'),
    ]
    LANG_CHOICES = [
        ('uz', "O'zbek"),
        ('ru', 'Русский'),
        ('en', 'English'),
    ]

    email          = models.EmailField(unique=True)
    role           = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    xp             = models.IntegerField(default=0)
    level          = models.IntegerField(default=1)
    streak         = models.IntegerField(default=0)
    last_active    = models.DateField(null=True, blank=True)
    avatar         = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio            = models.TextField(blank=True)
    preferred_lang = models.CharField(
        max_length=2,
        choices=LANG_CHOICES,
        default='uz',
        verbose_name="Dars tili",
    )

    USERNAME_FIELD  = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name        = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"

    def __str__(self):
        return f"{self.username} ({self.email})"

    def add_xp(self, amount: int):
        self.xp    += amount
        self.level  = (self.xp // 500) + 1
        self.save(update_fields=['xp', 'level'])

    def update_streak(self):
        today = date.today()
        if self.last_active is None:
            self.streak      = 1
            self.last_active = today
        elif self.last_active == today - timedelta(days=1):
            self.streak     += 1
            self.last_active = today
        elif self.last_active < today - timedelta(days=1):
            self.streak      = 1
            self.last_active = today
        self.save(update_fields=['streak', 'last_active'])


class CourseEnrollment(models.Model):
    user        = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    course      = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='enrollments',
        null=True,    # ← mavjud qatorlar uchun
        blank=True,
    )
    is_paid     = models.BooleanField(default=False)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together     = ('user', 'course')
        verbose_name        = "Yozilish"
        verbose_name_plural = "Yozilishlar"

    def __str__(self):
        return f"{self.user.username} → {self.course}"


class LessonProgress(models.Model):
    user         = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='progress',
    )
    course       = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    lesson       = models.ForeignKey(
        'courses.Lesson',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    completed    = models.BooleanField(default=False)
    xp_earned    = models.IntegerField(default=0)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together     = ('user', 'lesson')
        verbose_name        = "Dars progressi"
        verbose_name_plural = "Dars progresslari"

    def __str__(self):
        return f"{self.user.username} – {self.lesson} ({'✓' if self.completed else '…'})"


class Reward(models.Model):
    REWARD_TYPES = [
        ('discount', 'Chegirma'),
        ('badge',    'Badge'),
        ('bonus',    'Bonus XP'),
        ('premium',  'Premium'),
    ]

    user         = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='rewards',
    )
    reward_type  = models.CharField(max_length=20, choices=REWARD_TYPES)
    title        = models.CharField(max_length=100)
    xp_spent     = models.IntegerField(default=0)
    purchased_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = "Sovg'a"
        verbose_name_plural = "Sovg'alar"

    def __str__(self):
        return f"{self.user.username} – {self.title}"


class Notification(models.Model):
    sender     = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='sent_notifications',
    )
    recipient  = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='notifications',
    )
    message    = models.TextField()
    lang       = models.CharField(max_length=5, default='all')
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering            = ['-created_at']
        verbose_name        = "Xabar"
        verbose_name_plural = "Xabarlar"

    def __str__(self):
        return f"{self.sender.username} → {self.recipient.username}"