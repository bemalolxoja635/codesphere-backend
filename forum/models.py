# 📁 forum/models.py
from django.db import models
from django.conf import settings


class ForumPost(models.Model):
    author  = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='forum_posts')
    title   = models.CharField(max_length=300)
    body    = models.TextField()
    tag     = models.CharField(max_length=50, default='General')
    likes   = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_posts', blank=True)
    views   = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title

    @property
    def likes_count(self):
        return self.likes.count()

    @property
    def answers_count(self):
        return self.comments.count()


class ForumComment(models.Model):
    post    = models.ForeignKey(ForumPost, on_delete=models.CASCADE, related_name='comments')
    author  = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='forum_comments')
    body    = models.TextField()
    likes   = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_comments', blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created']

    def __str__(self):
        return f"{self.author} → {self.post}"

    @property
    def likes_count(self):
        return self.likes.count()