from django.shortcuts import render, redirect, get_object_or_404
from .models import OrderItem, Order
from .forms import OrderCreateForm
from cart.cart import Cart


def order_create(request):
    cart = Cart(request)
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save()

            for item in cart:
                OrderItem.objects.create(order=order,
                                         product=item['product'],
                                         price=item['price'],
                                         quantity=item['quantity'])

            cart.clear()

            # Zapisujemy ID w sesji
            session_orders = request.session.get('my_orders', [])
            session_orders.append(order.id)
            request.session['my_orders'] = session_orders
            request.session.modified = True

            # ZMIANA: Zamiast wyświetlać sukces, idziemy do płatności
            return redirect('orders:payment', order_id=order.id)

    else:
        form = OrderCreateForm()

    return render(request, 'orders/order/create.html', {'cart': cart, 'form': form})


# --- NOWE WIDOKI ---

def payment(request, order_id):
    """Krok 2: Strona z podsumowaniem i przyciskiem zapłać"""
    order_ids = request.session.get('my_orders', [])
    # Zabezpieczenie: czy to zamówienie tego użytkownika?
    order = get_object_or_404(Order, id=order_id)

    if order.id not in order_ids:
        return redirect('shop:product_list')

    return render(request, 'orders/order/payment.html', {'order': order})


def payment_process(request, order_id):
    """Krok 3: Przetwarzanie płatności i sukces"""
    order_ids = request.session.get('my_orders', [])
    order = get_object_or_404(Order, id=order_id)

    if order.id in order_ids:
        # Symulacja płatności
        order.paid = True
        order.save()

    return render(request, 'orders/order/success.html', {'order': order})


# --- POZOSTAŁE FUNKCJE (Moje Zamówienia, Anulowanie itd.) ---

def user_orders(request):
    order_ids = request.session.get('my_orders', [])
    orders = Order.objects.filter(id__in=order_ids).order_by('-created')
    return render(request, 'orders/order/my_orders.html', {'orders': orders})


def order_cancel(request, order_id):
    order_ids = request.session.get('my_orders', [])
    if order_id in order_ids:
        order = get_object_or_404(Order, id=order_id)
        order.cancelled = True
        order.save()
    return redirect('orders:user_orders')


# Funkcja order_pay z poprzedniego kroku staje się zbędna w tym nowym przepływie,
# ale możemy ją zostawić dla listy "Moje zamówienia".
def order_pay(request, order_id):
    order_ids = request.session.get('my_orders', [])
    if order_id in order_ids:
        order = get_object_or_404(Order, id=order_id)
        order.paid = True
        order.save()
    return redirect('orders:user_orders')