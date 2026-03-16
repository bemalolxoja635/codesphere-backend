# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: users/urls.py  (TO'LIQ, YAKUNIY VERSIYA)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    RegisterView,
    LoginView,
    LogoutView,
    ProfileView,
    ChangePasswordView,
    ProgressView,
    EnrollmentView,
    LeaderboardView,
    RewardView,
    InstructorStatsView,
    InstructorNotifyView,
    NotificationView,
)

urlpatterns = [
    # ── Auth ──────────────────────────────────────
    path('register/',          RegisterView.as_view()),
    path('login/',             LoginView.as_view()),
    path('logout/',            LogoutView.as_view()),
    path('refresh/',           TokenRefreshView.as_view()),

    # ── Profil ────────────────────────────────────
    path('profile/',           ProfileView.as_view()),
    path('change-password/',   ChangePasswordView.as_view()),

    # ── Progress & Enrollment ─────────────────────
    path('progress/',          ProgressView.as_view()),
    path('enrollments/',       EnrollmentView.as_view()),

    # ── Ijtimoiy ──────────────────────────────────
    path('leaderboard/',       LeaderboardView.as_view()),
    path('rewards/',           RewardView.as_view()),

    # ── Xabarlar (o'quvchi) ───────────────────────
    path('notifications/',     NotificationView.as_view()),

    # ── Instructor ────────────────────────────────
    path('instructor/stats/',  InstructorStatsView.as_view()),
    path('instructor/notify/', InstructorNotifyView.as_view()),
]