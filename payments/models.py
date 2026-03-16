# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: payments/models.py  — TO'LIQ YAKUNIY VERSIYA
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.db import models


class Payment(models.Model):
    METHOD_CHOICES = [
        ('click',  'Click'),
        ('payme',  'Payme'),
        ('uzcard', 'UzCard'),
        ('humo',   'Humo'),
        ('visa',   'Visa/Mastercard'),
    ]
    STATUS_CHOICES = [
        ('pending',  'Kutilmoqda'),
        ('success',  'Muvaffaqiyatli'),
        ('failed',   'Xato'),
        ('refunded', 'Qaytarildi'),
    ]

    user           = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='payments',
    )
    course_id      = models.PositiveIntegerField()
    course_name    = models.CharField(max_length=200, blank=True)
    amount         = models.DecimalField(max_digits=10, decimal_places=2)
    method         = models.CharField(max_length=20, choices=METHOD_CHOICES)
    status         = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    transaction_id = models.CharField(max_length=100, unique=True, blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = "To'lov"
        verbose_name_plural = "To'lovlar"
        ordering            = ['-created_at']

    def __str__(self):
        return f'{self.user} — {self.course_name} — ${self.amount} [{self.status}]'