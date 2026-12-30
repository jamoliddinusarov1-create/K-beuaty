from products.models import Product


def bag_contents(request):
    bag = request.session.get('bag', {})
    # Do'kondan o'chirilgan yoki sotuvda qolmagan mahsulot savatda hisobga olinmaydi
    products = Product.objects.filter(pk__in=bag.keys(), in_stock=True) if bag else []
    products = {str(product.pk): product for product in products}

    bag_items = []
    total = 0
    product_count = 0

    for item_id, quantity in bag.items():
        product = products.get(item_id)
        if product is None:
            continue
        subtotal = quantity * product.price
        total += subtotal
        product_count += quantity
        bag_items.append({
            'item_id': item_id,
            'quantity': quantity,
            'product': product,
            'subtotal': subtotal,
        })

    context = {
        'bag_items': bag_items,
        'total': total,
        'product_count': product_count,
    }
    return context
