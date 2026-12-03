from django.shortcuts import get_object_or_404, redirect ,render
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Cart, CartItem


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('product_detail', product_id=product.id)

@login_required
def view_cart(request):
    cart = Cart.objects.filter(user=request.user).first()

    cart_items = cart.items.select_related('product') if cart else []

    total = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    context = {
        'cart': cart,
        'cart_items': cart_items,
        'total': total,
    }

    return render(request, 'cart/cart.html', context)

@login_required
def update_quantity(request, item_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            cart__user=request.user
        )

        quantity = int(request.POST.get('quantity', 1))

        if quantity <= 0:
            cart_item.delete()
        else:
            cart_item.quantity = quantity
            cart_item.save()

    return redirect('view_cart')

@login_required
def remove_from_cart(request, item_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            cart__user=request.user
        )
        cart_item.delete()

    return redirect('view_cart')