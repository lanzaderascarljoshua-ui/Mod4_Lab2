from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_ratelimit.decorators import ratelimit
from django.contrib.auth.models import User
from .models import Payment
from .encryption import encrypt_data
import logging

logger = logging.getLogger(__name__)

@api_view(['POST'])
@ratelimit(key='ip', rate='5/m', block=True)
def create_payment(request):
    try:
        card = request.data.get('card_number')

        if not card:
            return Response({"error": "Card number is required"})

        encrypted = encrypt_data(card)

        default_user = User.objects.first()

        Payment.objects.create(
            user=default_user,
            encrypted_card=encrypted
        )

        logger.warning("Payment stored securely")

        return Response({
            "message": "Payment stored securely",
            "encrypted_data": encrypted
        })

    except Exception as e:
        logger.warning(f"Security error: {str(e)}")
        return Response({"error": str(e)})