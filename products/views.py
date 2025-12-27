from django.shortcuts import render

from django.db.models import Q
from .models import Product

def product_list(request):
    products = Product.objects.all()

    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if min_price and max_price:
        products = products.filter(
            Q(price__gte=min_price) & Q(price__lte=max_price)
        )

    return render(request, 'products/product_list.html', {
        'products': products
    })

