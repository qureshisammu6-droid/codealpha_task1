from django.shortcuts import render,get_object_or_404
from django.shortcuts import render
from .models import Product
def product_list(request):
    products = Product.objects.all()
    return render(request, "products/product_list.html", {"products": products})
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'products/product_detail.html', {'product': product})
from .models import Cart

def cart(request):
    carts = Cart.objects.all()
    return render(request, 'products/cart.html', {'carts': carts})
from django.shortcuts import redirect

def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')