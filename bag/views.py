from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from products.models import Product

# Bitta mahsulotdan savatga solish mumkin bo'lgan eng ko'p miqdor
MAX_QUANTITY = 99


def parse_quantity(request):
    """Formadagi miqdor. Butun son bo'lmasa, None qaytadi"""
    try:
        return int(request.POST.get('quantity', ''))
    except ValueError:
        return None


def view_bag(request):
    return render(request, 'bag/bag.html', {'max_quantity': MAX_QUANTITY})


@require_POST
def add_to_bag(request, item_id):
    product = get_object_or_404(Product, pk=item_id, in_stock=True)
    quantity = parse_quantity(request)
    redirect_url = request.POST.get('redirect_url', '')
    # Mijozni begona saytga yo'naltirib yuborishga yo'l qo'ymaymiz
    if not url_has_allowed_host_and_scheme(
        redirect_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        redirect_url = 'view_bag'

    if quantity is None or quantity < 1:
        messages.error(request, "Miqdor noto'g'ri kiritilgan")
        return redirect(redirect_url)

    bag = request.session.get('bag', {})
    key = str(item_id)
    bag[key] = min(bag.get(key, 0) + quantity, MAX_QUANTITY)
    request.session['bag'] = bag
    messages.success(request, f'{product.name} savatga qo\'shildi')
    return redirect(redirect_url)


@require_POST
def adjust_bag(request, item_id):
    product = get_object_or_404(Product, pk=item_id)
    quantity = parse_quantity(request)
    bag = request.session.get('bag', {})
    key = str(item_id)

    if quantity is None or key not in bag:
        messages.error(request, "Savatni yangilab bo'lmadi")
    elif quantity > 0:
        bag[key] = min(quantity, MAX_QUANTITY)
        messages.success(request, f'{product.name} miqdori yangilandi')
    else:
        bag.pop(key)
        messages.success(request, f'{product.name} savatdan olib tashlandi')

    request.session['bag'] = bag
    return redirect('view_bag')


@require_POST
def remove_from_bag(request, item_id):
    bag = request.session.get('bag', {})
    if bag.pop(str(item_id), None) is not None:
        request.session['bag'] = bag
        messages.success(request, 'Mahsulot savatdan olib tashlandi')
    return redirect('view_bag')
