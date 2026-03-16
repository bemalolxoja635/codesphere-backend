from django.urls import path
from .views import (
    CourseListView, CourseDetailView,
    LessonListView, LessonDetailView,
    LessonQuizView, QuizDetailView,
)

urlpatterns = [
    path('courses/',                         CourseListView.as_view()),
    path('courses/<int:pk>/',                CourseDetailView.as_view()),
    path('courses/<int:course_pk>/lessons/', LessonListView.as_view()),
    path('lessons/<int:pk>/',                LessonDetailView.as_view()),
    path('lessons/<int:lesson_pk>/quiz/',    LessonQuizView.as_view()),  # GET + POST
    path('quiz/<int:pk>/',                   QuizDetailView.as_view()),  # DELETE
]