# 📁 forum/serializers.py
from rest_framework import serializers
from .models import ForumPost, ForumComment


class ForumCommentSerializer(serializers.ModelSerializer):
    author_name   = serializers.SerializerMethodField()
    author_avatar = serializers.SerializerMethodField()
    likes_count   = serializers.ReadOnlyField()
    is_liked      = serializers.SerializerMethodField()

    class Meta:
        model  = ForumComment
        fields = ['id', 'post', 'author', 'author_name', 'author_avatar',
                  'body', 'likes_count', 'is_liked', 'created']
        read_only_fields = ['author', 'created']

    def get_author_name(self, obj):
        return obj.author.username

    def get_author_avatar(self, obj):
        return obj.author.username[0].upper() if obj.author.username else 'U'

    def get_is_liked(self, obj):
        req = self.context.get('request')
        if req and req.user.is_authenticated:
            return obj.likes.filter(pk=req.user.pk).exists()
        return False


class ForumPostSerializer(serializers.ModelSerializer):
    author_name   = serializers.SerializerMethodField()
    author_avatar = serializers.SerializerMethodField()
    likes_count   = serializers.ReadOnlyField()
    answers_count = serializers.ReadOnlyField()
    is_liked      = serializers.SerializerMethodField()
    comments      = ForumCommentSerializer(many=True, read_only=True)

    class Meta:
        model  = ForumPost
        fields = ['id', 'author', 'author_name', 'author_avatar',
                  'title', 'body', 'tag', 'views',
                  'likes_count', 'answers_count', 'is_liked',
                  'comments', 'created', 'updated']
        read_only_fields = ['author', 'views', 'created', 'updated']

    def get_author_name(self, obj):
        return obj.author.username

    def get_author_avatar(self, obj):
        return obj.author.username[0].upper() if obj.author.username else 'U'

    def get_is_liked(self, obj):
        req = self.context.get('request')
        if req and req.user.is_authenticated:
            return obj.likes.filter(pk=req.user.pk).exists()
        return False


class ForumPostListSerializer(ForumPostSerializer):
    """List uchun — comments chiqarmaydi (tezlik uchun)"""
    class Meta(ForumPostSerializer.Meta):
        fields = ['id', 'author', 'author_name', 'author_avatar',
                  'title', 'body', 'tag', 'views',
                  'likes_count', 'answers_count', 'is_liked',
                  'created']