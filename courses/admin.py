# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: courses/admin.py
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.contrib import admin
from .models import Course, Lesson, Quiz, Review


class LessonInline(admin.TabularInline):
    model  = Lesson
    extra  = 1
    fields = ('title_uz', 'order', 'week_number', 'video_url', 'xp_reward', 'is_free')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display   = ('title_uz', 'instructor', 'level', 'language', 'price', 'is_free', 'is_active', 'is_approved')
    list_filter    = ('level', 'language', 'is_free', 'is_active', 'is_approved')
    search_fields  = ('title_uz', 'instructor__email')
    list_editable  = ('is_active', 'is_approved')
    inlines        = [LessonInline]
    actions        = ['approve_courses']

    def approve_courses(self, request, queryset):
        queryset.update(is_approved=True, is_active=True)
        self.message_user(request, f'{queryset.count()} ta kurs tasdiqlandi')
    approve_courses.short_description = 'Tanlangan kurslarni tasdiqlash'


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display  = ('title_uz', 'course', 'order', 'week_number', 'xp_reward', 'duration_minutes')
    list_filter   = ('course', 'is_free')
    search_fields = ('title_uz', 'course__title_uz')
    ordering      = ('course', 'order')


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('question', 'lesson', 'answer')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'rating', 'created_at')
    list_filter  = ('rating',)