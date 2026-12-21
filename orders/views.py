"""Представления корзины и оформления заказа (ЛР1–6, вторая итерация)."""
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from catalog.models import Book

from .cart import Cart
from .forms import OrderCreateForm
from .models import Order, OrderItem


def notify_order(request, order, subject, message):
    """ЛР3 ФТ-11: уведомление покупателя о заказе и смене статуса."""
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [order.email])


@require_POST
def cart_add(request, book_id):
    """ФТ-3: добавление книги в корзину (только «В наличии»)."""
    cart = Cart(request)
    book = get_object_or_404(Book, id=book_id, status=Book.Status.AVAILABLE,
                             stock__gt=0)
    cart.add(book)
    return redirect("orders:cart_detail")


@require_POST
def cart_remove(request, book_id):
    cart = Cart(request)
    book = get_object_or_404(Book, id=book_id)
    cart.remove(book)
    return redirect("orders:cart_detail")


def cart_detail(request):
    cart = Cart(request)
    return render(request, "orders/cart/detail.html", {"cart": cart})


def order_create(request):
    """US-2/US-3, ФТ-4/ФТ-5: оформление заказа без регистрации.

    Оплата имитируется: платёжный шлюз не подключается, платёжные данные
    не запрашиваются (НФТ-3), заказ сразу получает статус «Оплачен».
    """
    cart = Cart(request)
    if not cart:
        return redirect("orders:cart_detail")
    if request.method == "POST":
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.status = Order.Status.PAID
            order.paid = True
            order.save()
            for item in cart:
                OrderItem.objects.create(order=order, book=item["book"],
                                         price=item["price"],
                                         quantity=item["quantity"])
            cart.clear()
            notify_order(
                request, order,
                f"Заказ №{order.id} в «КнигаМаг» оформлен",
                f"{order.first_name}, заказ №{order.id} на сумму "
                f"{order.get_total_cost()} BYN принят и ожидает обработки.\n"
                f"Статус: {order.get_status_display()}.")
            request.session["last_order_id"] = order.id
            return redirect("orders:order_created")
    else:
        form = OrderCreateForm()
    return render(request, "orders/order/create.html",
                  {"cart": cart, "form": form})


def order_created(request):
    order_id = request.session.get("last_order_id")
    order = get_object_or_404(Order, id=order_id) if order_id else None
    return render(request, "orders/order/created.html", {"order": order})
