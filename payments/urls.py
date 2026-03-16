# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: payments/urls.py
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from django.urls import path
from .views import (
    PaymentListView, PaymentConfirmView,
    PaymentStatusView, ClickWebhookView,
    PaymeWebhookView, AdminPaymentListView,
)

urlpatterns = [
    # Asosiy
    path('',                          PaymentListView.as_view()),           # GET tarix, POST yangi
    path('confirm/<str:transaction_id>/', PaymentConfirmView.as_view()),    # POST tasdiqlash
    path('status/<str:transaction_id>/',  PaymentStatusView.as_view()),     # GET holat

    # Webhooklar
    path('click/webhook/',            ClickWebhookView.as_view()),
    path('payme/webhook/',            PaymeWebhookView.as_view()),

    # Admin
    path('admin/all/',                AdminPaymentListView.as_view()),
]