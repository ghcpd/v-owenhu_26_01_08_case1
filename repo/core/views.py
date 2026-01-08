
from django.http import JsonResponse
from .models import Order

def order_status(request, order_id):
    order = Order.objects.filter(id=order_id).first()
    if not order:
        return JsonResponse({'error': 'not found'}, status=404)

    if order.is_active():
        code = 200
    else:
        code = 202

    return JsonResponse({
        'id': order.id,
        'status': order.status,
    }, status=code)
