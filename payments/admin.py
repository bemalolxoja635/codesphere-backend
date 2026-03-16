# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: payments/admin.py
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display   = ('user', 'course_name', 'amount', 'method', 'status', 'created_at')
    list_filter    = ('method', 'status')
    search_fields  = ('user__email', 'course_name', 'transaction_id')
    readonly_fields = ('transaction_id', 'created_at', 'updated_at')
    list_editable  = ('status',)
    ordering       = ('-created_at',)