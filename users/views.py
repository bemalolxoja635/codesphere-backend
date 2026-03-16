# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: users/views.py  (TO'LIQ, YAKUNIY VERSIYA)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from datetime import date

from django.core.mail import send_mail
from django.utils import timezone

from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from .models import User, CourseEnrollment, LessonProgress, Reward, Notification
from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    UserSerializer,
    ProfileUpdateSerializer,
    ProgressSerializer,
    EnrollmentSerializer,
    LeaderboardSerializer,
    RewardSerializer,
)


# ── Yordamchi ─────────────────────────────────────
def get_tokens(user):
    refresh = RefreshToken.for_user(user)
    return {'refresh': str(refresh), 'access': str(refresh.access_token)}


# ══════════════════════════════════════════════════
#  AUTH
# ══════════════════════════════════════════════════
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = RegisterSerializer(data=request.data)
        if ser.is_valid():
            user = ser.save()
            return Response(
                {'user': UserSerializer(user).data, 'tokens': get_tokens(user)},
                status=status.HTTP_201_CREATED,
            )
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = LoginSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
        user = ser.validated_data['user']
        today = date.today()
        if user.last_active is None or user.last_active < today:
            user.update_streak()
            user.add_xp(25)
        return Response({'user': UserSerializer(user).data, 'tokens': get_tokens(user)})


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            token = RefreshToken(request.data.get('refresh'))
            token.blacklist()
        except (TokenError, Exception):
            pass
        return Response({'detail': 'Chiqildi'})


# ══════════════════════════════════════════════════
#  PROFIL
# ══════════════════════════════════════════════════
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes     = [MultiPartParser, FormParser, JSONParser]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        ser = ProfileUpdateSerializer(request.user, data=request.data, partial=True)
        if ser.is_valid():
            user = ser.save()
            lang = request.data.get('preferred_lang')
            if lang in ('uz', 'ru', 'en'):
                user.preferred_lang = lang
                user.save(update_fields=['preferred_lang'])
            return Response(UserSerializer(user).data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        old  = request.data.get('old_password', '')
        new  = request.data.get('new_password', '')
        if not user.check_password(old):
            return Response({'old_password': ["Joriy parol noto'g'ri"]}, status=400)
        if len(new) < 6:
            return Response({'new_password': ["Kamida 6 ta belgi"]}, status=400)
        user.set_password(new)
        user.save()
        return Response({'detail': "Parol o'zgartirildi"})


# ══════════════════════════════════════════════════
#  PROGRESS
# ══════════════════════════════════════════════════
class ProgressView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = LessonProgress.objects.filter(user=request.user, completed=True)
        return Response(ProgressSerializer(qs, many=True).data)

    def post(self, request):
        course_id = request.data.get('course_id')
        lesson_id = request.data.get('lesson_id')
        if not course_id or not lesson_id:
            return Response({'error': 'course_id va lesson_id kerak'}, status=400)
        try:
            from courses.models import Course, Lesson
            course = Course.objects.get(id=course_id)
            lesson = Lesson.objects.get(id=lesson_id, course=course)
        except Exception:
            return Response({'error': 'Kurs yoki dars topilmadi'}, status=404)

        progress, created = LessonProgress.objects.get_or_create(
            user=request.user, lesson=lesson,
            defaults={'course': course},
        )
        if progress.completed:
            return Response({'detail': 'Allaqachon tugallangan', 'xp_earned': 0})

        progress.completed    = True
        progress.xp_earned    = lesson.xp_reward
        progress.completed_at = timezone.now()
        progress.course       = course
        progress.save()
        request.user.add_xp(lesson.xp_reward)

        return Response({
            'detail':    'Dars tugallandi',
            'xp_earned': lesson.xp_reward,
            'total_xp':  request.user.xp,
            'level':     request.user.level,
        })


# ══════════════════════════════════════════════════
#  ENROLLMENT
# ══════════════════════════════════════════════════
class EnrollmentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = CourseEnrollment.objects.filter(user=request.user).select_related('course')
        return Response(EnrollmentSerializer(qs, many=True).data)

    def post(self, request):
        course_id = request.data.get('course_id')
        if not course_id:
            return Response({'error': 'course_id kerak'}, status=400)
        try:
            from courses.models import Course
            course = Course.objects.get(id=course_id)
        except Exception:
            return Response({'error': 'Kurs topilmadi'}, status=404)

        enrollment, created = CourseEnrollment.objects.get_or_create(
            user=request.user, course=course,
            defaults={'is_paid': course.is_free},
        )
        if not created:
            return Response({'detail': 'Allaqachon yozilgan'})
        return Response({'detail': 'Kursga yozildingiz', 'course_id': course.id})


# ══════════════════════════════════════════════════
#  LEADERBOARD
# ══════════════════════════════════════════════════
class LeaderboardView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        users = User.objects.filter(is_active=True).order_by('-xp')[:50]
        return Response(LeaderboardSerializer(users, many=True).data)


# ══════════════════════════════════════════════════
#  REWARDS
# ══════════════════════════════════════════════════
class RewardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Reward.objects.filter(user=request.user).order_by('-purchased_at')
        return Response(RewardSerializer(qs, many=True).data)

    def post(self, request):
        reward_type = request.data.get('reward_type')
        title       = request.data.get('title')
        xp_cost     = int(request.data.get('xp_cost', 0))

        if not reward_type or not title or xp_cost <= 0:
            return Response({'error': 'reward_type, title, xp_cost kerak'}, status=400)
        if request.user.xp < xp_cost:
            return Response({'error': f'XP yetarli emas. Kerak: {xp_cost}'}, status=400)
        if Reward.objects.filter(user=request.user, title=title).exists():
            return Response({'error': "Bu sovg'a allaqachon olingan"}, status=400)

        request.user.xp -= xp_cost
        request.user.save(update_fields=['xp'])
        reward = Reward.objects.create(
            user=request.user, reward_type=reward_type,
            title=title, xp_spent=xp_cost,
        )
        return Response(RewardSerializer(reward).data, status=201)


# ══════════════════════════════════════════════════
#  INSTRUCTOR — STATISTIKA
# ══════════════════════════════════════════════════
class InstructorStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role not in ('instructor', 'admin'):
            return Response({'error': "Ruxsat yo'q"}, status=403)

        enrollments = CourseEnrollment.objects.filter(
            course__instructor=request.user
        ).select_related('user', 'course')

        students_data = []
        lang_counts   = {'uz': 0, 'ru': 0, 'en': 0}
        seen_ids      = set()

        for e in enrollments:
            u_lang = getattr(e.user, 'preferred_lang', 'uz') or 'uz'
            lang_counts[u_lang] = lang_counts.get(u_lang, 0) + 1

            if e.user.id not in seen_ids:
                seen_ids.add(e.user.id)
                total = e.course.lessons.count()
                done  = LessonProgress.objects.filter(
                    user=e.user, course=e.course, completed=True
                ).count()
                pct = int(done / total * 100) if total else 0
                students_data.append({
                    'id':       e.user.id,
                    'username': e.user.username,
                    'email':    e.user.email,
                    'lang':     u_lang,
                    'xp':       e.user.xp,
                    'progress': pct,
                })

        total_count = len(students_data)
        lang_stats  = [
            {'lang': l, 'count': c, 'pct': int(c / total_count * 100) if total_count else 0}
            for l, c in lang_counts.items() if c > 0
        ]

        return Response({
            'lang_stats': sorted(lang_stats, key=lambda x: -x['count']),
            'students':   students_data,
            'total':      total_count,
        })


# ══════════════════════════════════════════════════
#  INSTRUCTOR — XABAR YUBORISH
# ══════════════════════════════════════════════════
class InstructorNotifyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role not in ('instructor', 'admin'):
            return Response({'error': "Ruxsat yo'q"}, status=403)

        lang    = request.data.get('lang', 'all')
        message = request.data.get('message', '').strip()
        if not message:
            return Response({'error': "Xabar matni bo'sh"}, status=400)

        enrollments  = CourseEnrollment.objects.filter(
            course__instructor=request.user
        ).select_related('user')

        target_users = []
        seen_ids     = set()
        for e in enrollments:
            if e.user.id in seen_ids:
                continue
            seen_ids.add(e.user.id)
            u_lang = getattr(e.user, 'preferred_lang', 'uz') or 'uz'
            if lang == 'all' or u_lang == lang:
                target_users.append(e.user)

        notifications = [
            Notification(sender=request.user, recipient=u, message=message, lang=lang)
            for u in target_users
        ]
        Notification.objects.bulk_create(notifications)

        for u in target_users:
            try:
                send_mail(
                    subject        = f'CodeSphere — {request.user.username} dan xabar',
                    message        = message,
                    from_email     = 'noreply@codesphere.uz',
                    recipient_list = [u.email],
                    fail_silently  = True,
                )
            except Exception:
                pass

        return Response({'sent_to': len(target_users), 'lang': lang, 'detail': 'Yuborildi'})


# ══════════════════════════════════════════════════
#  XABARLAR (o'quvchi)
# ══════════════════════════════════════════════════
class NotificationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        notifs = Notification.objects.filter(
            recipient=request.user
        ).order_by('-created_at')[:30]
        data = [
            {'id': n.id, 'sender': n.sender.username,
             'message': n.message, 'is_read': n.is_read, 'created_at': n.created_at}
            for n in notifs
        ]
        return Response(data)

    def patch(self, request):
        Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
        return Response({'detail': "Barchasi o'qildi"})