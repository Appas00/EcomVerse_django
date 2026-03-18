from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, Cart, Order, OrderItem


def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    category_slug = request.GET.get('category')
    search_query = request.GET.get('q', '')

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    else:
        category = None

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )

    return render(request, 'home.html', {
        'products': products,
        'categories': categories,
        'active_category': category,
        'search_query': search_query,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, available=True)
    related = Product.objects.filter(category=product.category, available=True).exclude(pk=pk)[:4]
    return render(request, 'product_detail.html', {
        'product': product,
        'related': related,
    })


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk, available=True)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
        messages.success(request, f'Updated quantity for "{product.name}".')
    else:
        messages.success(request, f'"{product.name}" added to cart.')
    return redirect('cart')


@login_required
def remove_from_cart(request, pk):
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')


@login_required
def update_cart(request, pk):
    cart_item = get_object_or_404(Cart, pk=pk, user=request.user)
    quantity = int(request.POST.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    total = sum(item.get_total_price() for item in cart_items)
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    total = sum(item.get_total_price() for item in cart_items)

    if request.method == 'POST':
        address = request.POST.get('address', '').strip()
        if not address:
            messages.error(request, 'Please enter a delivery address.')
            return render(request, 'checkout.html', {'cart_items': cart_items, 'total': total})

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            address=address,
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
            )
        cart_items.delete()
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order_success', pk=order.id)

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total,
    })


@login_required
def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'order_success.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'order_history.html', {'orders': orders})
