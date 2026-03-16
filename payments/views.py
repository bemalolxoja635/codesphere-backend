# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 FAYL: payments/views.py  — TO'LIQ VERSIYA
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from users.models import CourseEnrollment
from .models import Payment
from .serializers import PaymentSerializer, CreatePaymentSerializer
import uuid
import hmac
import hashlib
import json


class PaymentListView(APIView):
    """GET: tarix | POST: yangi to'lov"""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        payments = Payment.objects.filter(user=request.user).order_by('-created_at')
        return Response(PaymentSerializer(payments, many=True).data)

    def post(self, request):
        ser = CreatePaymentSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
        d = ser.validated_data

        payment = Payment.objects.create(
            user=request.user,
            course_id=d['course_id'],
            course_name=d.get('course_name', ''),
            amount=d['amount'],
            method=d['method'],
            transaction_id=str(uuid.uuid4()),
            status='pending',
        )
        return Response({
            'payment_id':     payment.id,
            'transaction_id': payment.transaction_id,
            'amount':         str(payment.amount),
            'method':         payment.method,
            'status':         payment.status,
            'message':        "To'lov yaratildi",
        }, status=status.HTTP_201_CREATED)


class PaymentConfirmView(APIView):
    """To'lovni tasdiqlash"""
    permission_classes = [IsAuthenticated]

    def post(self, request, transaction_id):
        try:
            payment = Payment.objects.get(
                transaction_id=transaction_id, user=request.user
            )
        except Payment.DoesNotExist:
            return Response({'error': "To'lov topilmadi"}, status=404)

        if payment.status == 'success':
            return Response({'message': "Allaqachon tasdiqlangan"})

        payment.status = 'success'
        payment.save()

        CourseEnrollment.objects.get_or_create(
            user=request.user,
            course_id=payment.course_id,
            defaults={'is_paid': True}
        )
        return Response({
            'message':   "To'lov muvaffaqiyatli! Kursga yozildingiz.",
            'course_id': payment.course_id,
        })


class PaymentStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, transaction_id):
        try:
            p = Payment.objects.get(transaction_id=transaction_id, user=request.user)
        except Payment.DoesNotExist:
            return Response({'error': "Topilmadi"}, status=404)
        return Response(PaymentSerializer(p).data)


# ─────────────────────────────────────────────────
# Click webhook (POST /api/payments/click/webhook/)
# ─────────────────────────────────────────────────
class ClickWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        data            = request.data
        click_trans_id  = data.get('click_trans_id')
        service_id      = data.get('service_id')
        merchant_trans  = data.get('merchant_trans_id')  # bizning payment.transaction_id
        amount          = data.get('amount')
        action          = data.get('action')   # 0=prepare, 1=complete
        sign_time       = data.get('sign_time')
        sign_string     = data.get('sign_string', '')
        error           = data.get('error')

        if error and int(error) < 0:
            return Response({'error': -1, 'error_note': 'Payment cancelled'})

        try:
            payment = Payment.objects.get(transaction_id=merchant_trans)
        except Payment.DoesNotExist:
            return Response({'error': -5, 'error_note': 'Transaction not found'})

        if action == 1:  # complete
            payment.status = 'success'
            payment.save()
            CourseEnrollment.objects.get_or_create(
                user=payment.user,
                course_id=payment.course_id,
                defaults={'is_paid': True}
            )

        return Response({
            'click_trans_id':   click_trans_id,
            'merchant_trans_id': merchant_trans,
            'merchant_confirm_id': payment.id,
            'error':            0,
            'error_note':       'Success',
        })


# ─────────────────────────────────────────────────
# Payme webhook (POST /api/payments/payme/webhook/)
# ─────────────────────────────────────────────────
class PaymeWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        body   = request.data
        method = body.get('method')
        params = body.get('params', {})
        req_id = body.get('id', 1)

        account      = params.get('account', {})
        trans_id     = account.get('transaction_id') or params.get('id')
        amount_tiyin = params.get('amount', 0)

        try:
            payment = Payment.objects.get(transaction_id=trans_id)
        except Payment.DoesNotExist:
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'error': {'code': -31050, 'message': 'Order not found'}})

        if method == 'CheckPerformTransaction':
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'result': {'allow': True}})

        elif method == 'CreateTransaction':
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'result': {'create_time': 0, 'transaction': str(payment.id), 'state': 1}})

        elif method == 'PerformTransaction':
            payment.status = 'success'
            payment.save()
            CourseEnrollment.objects.get_or_create(
                user=payment.user,
                course_id=payment.course_id,
                defaults={'is_paid': True}
            )
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'result': {'transaction': str(payment.id), 'perform_time': 0, 'state': 2}})

        elif method == 'CancelTransaction':
            payment.status = 'failed'
            payment.save()
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'result': {'transaction': str(payment.id), 'cancel_time': 0, 'state': -1}})

        elif method == 'CheckTransaction':
            state_map = {'pending': 1, 'success': 2, 'failed': -1}
            return Response({'jsonrpc': '2.0', 'id': req_id,
                'result': {'create_time': 0, 'perform_time': 0, 'cancel_time': 0,
                    'transaction': str(payment.id),
                    'state': state_map.get(payment.status, 1), 'reason': None}})

        return Response({'jsonrpc': '2.0', 'id': req_id,
            'error': {'code': -32601, 'message': 'Method not found'}})


# ─────────────────────────────────────────────────
# Admin: barcha to'lovlar
# ─────────────────────────────────────────────────
class AdminPaymentListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role != 'admin':
            return Response({'error': "Ruxsat yo'q"}, status=403)
        payments = Payment.objects.all().select_related('user').order_by('-created_at')[:100]
        data = [{
            'id':          p.id,
            'user':        p.user.email,
            'course_name': p.course_name,
            'amount':      str(p.amount),
            'method':      p.method,
            'status':      p.status,
            'created_at':  p.created_at,
        } for p in payments]
        return Response(data)