from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from cart.models import Cart
from .forms import CheckoutForm
from .models import Order, OrderItem


@login_required
def checkout(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart or not cart.items.exists():
        return redirect('view_cart')

    cart_items = cart.items.select_related('product')

    total = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    if request.method == 'POST':
        form = CheckoutForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_amount = total
            order.save()

            # Save each product in the order
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )

            # Clear the cart after placing the order
            cart_items.delete()

            return redirect('order_success', order_id=order.id)

    else:
        form = CheckoutForm()

    context = {
        'form': form,
        'cart_items': cart_items,
        'total': total,
    }

    return render(request, 'orders/checkout.html', context)

@login_required
def order_success(request, order_id):

    from django.shortcuts import get_object_or_404
    from .models import Order

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'orders/order_success.html',
        {'order': order}
    )

@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders/my_orders.html',
        {'orders': orders}
    )

@login_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order.objects.prefetch_related('items__product'),
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'orders/order_detail.html',
        {'order': order}
    )