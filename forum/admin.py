# 📁 forum/admin.py
from django.contrib import admin
from .models import ForumPost, ForumComment

@admin.register(ForumPost)
class ForumPostAdmin(admin.ModelAdmin):
    list_display  = ['title', 'author', 'tag', 'likes_count', 'answers_count', 'created']
    list_filter   = ['tag', 'created']
    search_fields = ['title', 'body', 'author__username']

@admin.register(ForumComment)
class ForumCommentAdmin(admin.ModelAdmin):
    list_display  = ['author', 'post', 'likes_count', 'created']
    search_fields = ['body', 'author__username']