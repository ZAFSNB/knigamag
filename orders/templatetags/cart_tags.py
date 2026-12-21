from django import template

from orders.cart import Cart

register = template.Library()


@register.simple_tag(takes_context=True)
def cart_item_count(context):
    """Число книг в корзине для навигации (ЛР3 ФТ-3)."""
    return len(Cart(context["request"]))
