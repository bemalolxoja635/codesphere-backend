# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: users/admin.py
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, CourseEnrollment, LessonProgress, Reward, Notification


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display  = ('email', 'username', 'role', 'xp', 'level', 'streak', 'preferred_lang', 'is_active')
    list_filter   = ('role', 'preferred_lang', 'is_active')
    search_fields = ('email', 'username')
    ordering      = ('-date_joined',)

    fieldsets = UserAdmin.fieldsets + (
        ('CodeSphere', {'fields': ('role', 'xp', 'level', 'streak', 'last_active', 'avatar', 'bio', 'preferred_lang')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('CodeSphere', {'fields': ('role', 'preferred_lang')}),
    )


@admin.register(CourseEnrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display  = ('user', 'course', 'is_paid', 'enrolled_at')
    list_filter   = ('is_paid',)
    search_fields = ('user__email', 'user__username')


@admin.register(LessonProgress)
class ProgressAdmin(admin.ModelAdmin):
    list_display  = ('user', 'lesson', 'completed', 'xp_earned', 'completed_at')
    list_filter   = ('completed',)
    search_fields = ('user__email',)


@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'reward_type', 'xp_spent', 'purchased_at')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display  = ('sender', 'recipient', 'lang', 'is_read', 'created_at')
    list_filter   = ('lang', 'is_read')