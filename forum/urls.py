# 📁 forum/urls.py
from django.urls import path
from .views import (
    ForumPostListView, ForumPostDetailView, ForumPostLikeView,
    ForumCommentListView, ForumCommentDetailView, ForumCommentLikeView,
)

urlpatterns = [
    path('posts/',                       ForumPostListView.as_view()),
    path('posts/<int:pk>/',              ForumPostDetailView.as_view()),
    path('posts/<int:pk>/like/',         ForumPostLikeView.as_view()),
    path('posts/<int:pk>/comments/',     ForumCommentListView.as_view()),
    path('comments/<int:pk>/',           ForumCommentDetailView.as_view()),
    path('comments/<int:pk>/like/',      ForumCommentLikeView.as_view()),
]