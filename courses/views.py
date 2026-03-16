# 📁 courses/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from .models import Course, Lesson, Quiz
from .serializers import CourseSerializer, LessonSerializer, QuizSerializer


class CourseListView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        qs = Course.objects.filter(is_active=True)
        level  = request.query_params.get('level')
        lang   = request.query_params.get('lang')
        free   = request.query_params.get('free')
        search = request.query_params.get('search') or request.query_params.get('q')
        if level:  qs = qs.filter(level=level)
        if lang:   qs = qs.filter(language=lang)
        if free == 'true':  qs = qs.filter(is_free=True)
        if free == 'false': qs = qs.filter(is_free=False)
        if search:
            qs = (qs.filter(title_uz__icontains=search) |
                  qs.filter(title_ru__icontains=search) |
                  qs.filter(title_en__icontains=search)).distinct()
        return Response(CourseSerializer(qs, many=True, context={'request': request}).data)

    def post(self, request):
        if not request.user.is_authenticated:
            return Response({'error': 'Login qiling'}, status=401)
        if request.user.role not in ('instructor', 'admin'):
            return Response({'error': "Faqat o'qituvchilar kurs yarata oladi"}, status=403)
        ser = CourseSerializer(data=request.data, context={'request': request})
        if ser.is_valid():
            course = ser.save(instructor=request.user)
            return Response(CourseSerializer(course, context={'request': request}).data, status=201)
        return Response(ser.errors, status=400)


class CourseDetailView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        try:
            course = Course.objects.get(pk=pk, is_active=True)
        except Course.DoesNotExist:
            return Response({'error': 'Kurs topilmadi'}, status=404)
        return Response(CourseSerializer(course, context={'request': request}).data)

    def patch(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        ser = CourseSerializer(course, data=request.data, partial=True, context={'request': request})
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=400)

    def delete(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        course.is_active = False
        course.save()
        return Response({'message': "O'chirildi"})


class LessonListView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, course_pk):
        lessons = Lesson.objects.filter(course_id=course_pk).order_by('order')
        return Response(LessonSerializer(lessons, many=True).data)

    def post(self, request, course_pk):
        if not request.user.is_authenticated:
            return Response({'error': 'Login qiling'}, status=401)
        try:
            course = Course.objects.get(pk=course_pk)
        except Course.DoesNotExist:
            return Response({'error': 'Kurs topilmadi'}, status=404)
        if course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        ser = LessonSerializer(data=request.data)
        if ser.is_valid():
            lesson = ser.save(course=course)
            return Response(LessonSerializer(lesson).data, status=201)
        return Response(ser.errors, status=400)


class LessonDetailView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        try:
            lesson = Lesson.objects.select_related('course').get(pk=pk)
        except Lesson.DoesNotExist:
            return Response({'error': 'Dars topilmadi'}, status=404)
        return Response(LessonSerializer(lesson).data)

    def patch(self, request, pk):
        try:
            lesson = Lesson.objects.select_related('course').get(pk=pk)
        except Lesson.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if lesson.course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        ser = LessonSerializer(lesson, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=400)


class LessonQuizView(APIView):
    """GET /api/courses/lessons/:id/quiz/  — ro'yxat
       POST /api/courses/lessons/:id/quiz/ — yangi savol (o'qituvchi)"""
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, lesson_pk):
        try:
            Lesson.objects.get(pk=lesson_pk)
        except Lesson.DoesNotExist:
            return Response({'error': 'Dars topilmadi'}, status=404)
        quizzes = Quiz.objects.filter(lesson_id=lesson_pk)
        return Response(QuizSerializer(quizzes, many=True).data)

    def post(self, request, lesson_pk):
        if not request.user.is_authenticated:
            return Response({'error': 'Login qiling'}, status=401)
        try:
            lesson = Lesson.objects.select_related('course__instructor').get(pk=lesson_pk)
        except Lesson.DoesNotExist:
            return Response({'error': 'Dars topilmadi'}, status=404)
        # Faqat kurs o'qituvchisi yoki admin
        if lesson.course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q — faqat kurs o'qituvchisi"}, status=403)
        ser = QuizSerializer(data=request.data)
        if ser.is_valid():
            quiz = ser.save(lesson=lesson)
            return Response(QuizSerializer(quiz).data, status=201)
        return Response(ser.errors, status=400)


class QuizDetailView(APIView):
    """DELETE /api/courses/quiz/:id/"""
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            quiz = Quiz.objects.select_related('lesson__course__instructor').get(pk=pk)
        except Quiz.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if quiz.lesson.course.instructor != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        quiz.delete()
        return Response({'message': "O'chirildi"})