# 📁 forum/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from .models import ForumPost, ForumComment
from .serializers import (
    ForumPostSerializer, ForumPostListSerializer, ForumCommentSerializer
)


class ForumPostListView(APIView):
    """GET /api/forum/posts/  — ro'yxat
       POST /api/forum/posts/ — yangi post"""
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        qs = ForumPost.objects.all()
        tag    = request.query_params.get('tag')
        search = request.query_params.get('q') or request.query_params.get('search')
        if tag and tag not in ('Barchasi', 'All', 'Все'):
            qs = qs.filter(tag=tag)
        if search:
            qs = qs.filter(title__icontains=search) | qs.filter(body__icontains=search)
        qs = qs.distinct()
        return Response(ForumPostListSerializer(qs, many=True, context={'request': request}).data)

    def post(self, request):
        ser = ForumPostSerializer(data=request.data, context={'request': request})
        if ser.is_valid():
            post = ser.save(author=request.user)
            return Response(ForumPostListSerializer(post, context={'request': request}).data, status=201)
        return Response(ser.errors, status=400)


class ForumPostDetailView(APIView):
    """GET  /api/forum/posts/:id/ — detail (comments bilan)
       PATCH/DELETE — faqat muallif"""
    permission_classes = [IsAuthenticatedOrReadOnly]

    def _get(self, pk):
        try:
            return ForumPost.objects.get(pk=pk)
        except ForumPost.DoesNotExist:
            return None

    def get(self, request, pk):
        post = self._get(pk)
        if not post:
            return Response({'error': 'Topilmadi'}, status=404)
        post.views += 1
        post.save(update_fields=['views'])
        return Response(ForumPostSerializer(post, context={'request': request}).data)

    def patch(self, request, pk):
        post = self._get(pk)
        if not post:
            return Response({'error': 'Topilmadi'}, status=404)
        if post.author != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        ser = ForumPostSerializer(post, data=request.data, partial=True, context={'request': request})
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=400)

    def delete(self, request, pk):
        post = self._get(pk)
        if not post:
            return Response({'error': 'Topilmadi'}, status=404)
        if post.author != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        post.delete()
        return Response({'message': "O'chirildi"})


class ForumPostLikeView(APIView):
    """POST /api/forum/posts/:id/like/ — like toggle"""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            post = ForumPost.objects.get(pk=pk)
        except ForumPost.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if post.likes.filter(pk=request.user.pk).exists():
            post.likes.remove(request.user)
            liked = False
        else:
            post.likes.add(request.user)
            liked = True
        return Response({'liked': liked, 'likes_count': post.likes_count})


class ForumCommentListView(APIView):
    """GET  /api/forum/posts/:id/comments/ — izohlar
       POST /api/forum/posts/:id/comments/ — yangi izoh"""
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        comments = ForumComment.objects.filter(post_id=pk)
        return Response(ForumCommentSerializer(comments, many=True, context={'request': request}).data)

    def post(self, request, pk):
        try:
            post = ForumPost.objects.get(pk=pk)
        except ForumPost.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        ser = ForumCommentSerializer(data=request.data, context={'request': request})
        if ser.is_valid():
            comment = ser.save(author=request.user, post=post)
            return Response(ForumCommentSerializer(comment, context={'request': request}).data, status=201)
        return Response(ser.errors, status=400)


class ForumCommentDetailView(APIView):
    """DELETE /api/forum/comments/:id/"""
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            comment = ForumComment.objects.get(pk=pk)
        except ForumComment.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if comment.author != request.user and request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        comment.delete()
        return Response({'message': "O'chirildi"})


class ForumCommentLikeView(APIView):
    """POST /api/forum/comments/:id/like/"""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            comment = ForumComment.objects.get(pk=pk)
        except ForumComment.DoesNotExist:
            return Response({'error': 'Topilmadi'}, status=404)
        if comment.likes.filter(pk=request.user.pk).exists():
            comment.likes.remove(request.user)
            liked = False
        else:
            comment.likes.add(request.user)
            liked = True
        return Response({'liked': liked, 'likes_count': comment.likes_count})