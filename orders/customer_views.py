from django.db.models import Q
from django.shortcuts import render

from .models import Order


def my_orders(request):
    """Mijozning shu brauzerdan va (kirgan bo'lsa) o'z hisobidan bergan buyurtmalari"""
    owned = Q(pk__in=request.session.get('order_ids', []))
    if request.user.is_authenticated:
        owned |= Q(user=request.user)
    orders = Order.objects.filter(owned).prefetch_related('items').order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})
