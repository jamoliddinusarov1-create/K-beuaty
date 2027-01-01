from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.http import Http404
from bag.contexts import bag_contents
from .forms import OrderForm
from orders.models import Order, OrderItem


def checkout(request):
    current_bag = bag_contents(request)
    if not current_bag['bag_items']:
        messages.error(request, "Savatingiz bo'sh")
        return redirect('products')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.amount = current_bag['total']
            if request.user.is_authenticated:
                order.user = request.user
            # Buyurtma va uning mahsulotlari yo birga saqlanadi, yo umuman saqlanmaydi
            with transaction.atomic():
                order.save()
                OrderItem.objects.bulk_create([
                    OrderItem(
                        order=order,
                        product=item['product'],
                        product_name=item['product'].name,
                        price=item['product'].price,
                        quantity=item['quantity'],
                    )
                    for item in current_bag['bag_items']
                ])

            request.session['bag'] = {}  # savatni tozalash
            # Buyurtma sahifasini faqat shu mijoz ocha olishi uchun eslab qolamiz
            request.session['order_ids'] = request.session.get('order_ids', []) + [order.id]

            return redirect('checkout_success', order_number=order.id)
        else:
            messages.error(request, "Iltimos, formani to'g'ri to'ldiring")
    else:
        form = OrderForm()

    context = {
        'form': form,
        'total': current_bag['total'],
    }
    return render(request, 'checkout/checkout.html', context)


def checkout_success(request, order_number):
    # Begona odam boshqa mijozning buyurtmasini ko'ra olmasligi kerak
    if order_number not in request.session.get('order_ids', []):
        raise Http404("Buyurtma topilmadi")

    # Agar buyurtma topilmasa, crash bo'lmasdan foydalanuvchiga chiroyli 404 sahifasini ko'rsatadi
    order = get_object_or_404(Order, id=order_number)
    context = {
        'order': order,
    }
    return render(request, 'checkout/checkout_success.html', context)