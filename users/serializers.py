# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: users/serializers.py  (TO'LIQ, YAKUNIY)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.contrib.auth import authenticate
from rest_framework import serializers

from .models import User, CourseEnrollment, LessonProgress, Reward


class RegisterSerializer(serializers.ModelSerializer):
    password  = serializers.CharField(write_only=True, min_length=6)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model  = User
        fields = ['email', 'username', 'password', 'password2', 'role', 'preferred_lang']
        extra_kwargs = {
            'role':           {'required': False},
            'preferred_lang': {'required': False},
        }

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({'password': 'Parollar mos emas'})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user     = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    email    = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(email=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Email yoki parol noto'g'ri")
        if not user.is_active:
            raise serializers.ValidationError('Hisob faol emas')
        data['user'] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    avatar_url = serializers.SerializerMethodField()

    class Meta:
        model  = User
        fields = [
            'id', 'email', 'username', 'role',
            'xp', 'level', 'streak', 'last_active',
            'avatar', 'avatar_url', 'bio',
            'preferred_lang',
        ]
        read_only_fields = ['xp', 'level', 'streak', 'last_active']

    def get_avatar_url(self, obj):
        if obj.avatar:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.avatar.url)
            return obj.avatar.url
        return None


class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['username', 'bio', 'avatar', 'preferred_lang']


class ProgressSerializer(serializers.ModelSerializer):
    lesson_id    = serializers.IntegerField(source='lesson.id')
    course_id    = serializers.IntegerField(source='course.id')
    lesson_title = serializers.CharField(source='lesson.title_uz')

    class Meta:
        model  = LessonProgress
        fields = ['id', 'lesson_id', 'course_id', 'lesson_title',
                  'completed', 'xp_earned', 'completed_at']


class EnrollmentSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source='course.title_uz')
    course_emoji = serializers.CharField(source='course.emoji')
    course_id    = serializers.IntegerField(source='course.id')

    class Meta:
        model  = CourseEnrollment
        fields = ['id', 'course_id', 'course_title', 'course_emoji',
                  'is_paid', 'enrolled_at']


class LeaderboardSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['id', 'username', 'xp', 'level', 'streak', 'avatar']


class RewardSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Reward
        fields = ['id', 'reward_type', 'title', 'xp_spent', 'purchased_at']