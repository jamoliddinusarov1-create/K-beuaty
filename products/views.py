from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Product

def all_products(request):
    products = Product.objects.filter(in_stock=True).order_by('-created_at', '-pk')
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '')

    if category_slug:
        products = products.filter(category__slug=category_slug)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    context = {
        'products': products,
        # Faqat ichida sotuvdagi mahsuloti bor kategoriyalar ko'rsatiladi
        'categories': Category.objects.filter(products__in_stock=True).distinct().order_by('name'),
        'query': query,
        'category_slug': category_slug,
    }

    return render(request, 'products/products.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    context = {
        'product': product,
    }

    return render(request, 'products/products_detail.html', context)