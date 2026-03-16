# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: payments/serializers.py
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Payment
        fields = [
            'id', 'course_id', 'course_name', 'amount',
            'method', 'status', 'transaction_id', 'created_at',
        ]


class CreatePaymentSerializer(serializers.Serializer):
    course_id   = serializers.IntegerField()
    course_name = serializers.CharField(max_length=200, required=False, default='')
    amount      = serializers.DecimalField(max_digits=10, decimal_places=2)
    method      = serializers.ChoiceField(choices=['click', 'payme', 'uzcard', 'humo', 'visa'])