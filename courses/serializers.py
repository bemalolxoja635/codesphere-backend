from rest_framework import serializers
from .models import Course, Lesson, Quiz


class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Quiz
        fields = ['id', 'question', 'option_a', 'option_b', 'option_c', 'option_d', 'answer']
        # answer maydoni faqat o'qituvchi/admin ko'radi — student uchun kerak emas,
        # lekin tekshirish frontend tomonida amalga oshiriladi


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Lesson
        fields = [
            'id', 'course', 'title_uz', 'title_ru', 'title_en',
            'content_uz', 'content_ru', 'content_en',
            'video_url', 'code_sample', 'order',
            'xp_reward', 'week_number', 'duration_minutes', 'is_free',
        ]
        read_only_fields = ['course']


class CourseSerializer(serializers.ModelSerializer):
    total_lessons         = serializers.ReadOnlyField()
    total_students        = serializers.ReadOnlyField()
    avg_rating            = serializers.ReadOnlyField()
    instructor_name       = serializers.SerializerMethodField()
    first_lesson_video_id = serializers.SerializerMethodField()

    class Meta:
        model  = Course
        fields = [
            'id', 'title_uz', 'title_ru', 'title_en',
            'desc_uz', 'desc_ru', 'desc_en',
            'emoji', 'level', 'language', 'price', 'is_free',
            'is_active', 'is_approved', 'thumbnail',
            'total_lessons', 'total_students', 'avg_rating',
            'instructor', 'instructor_name', 'created_at',
            'first_lesson_video_id',
        ]
        read_only_fields = ['instructor', 'is_approved', 'created_at']

    def get_instructor_name(self, obj):
        return obj.instructor.username if obj.instructor else ''

    def get_first_lesson_video_id(self, obj):
        first = obj.lessons.order_by('order').first()
        if not first or not first.video_url:
            return None
        url = first.video_url
        if 'embed/'    in url: return url.split('embed/')[-1].split('?')[0].strip()
        if 'watch?v='  in url: return url.split('watch?v=')[-1].split('&')[0].strip()
        if 'youtu.be/' in url: return url.split('youtu.be/')[-1].split('?')[0].strip()
        return None