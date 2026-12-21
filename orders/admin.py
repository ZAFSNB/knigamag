"""Управление заказами менеджером (ЛР3 ФТ-8, US-5) и уведомления ФТ-11."""
from django.contrib import admin
from django.core.mail import send_mail
from django.conf import settings

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ["book", "price", "quantity"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "first_name", "last_name", "email", "created",
                    "status", "paid", "get_total_cost"]
    list_filter = ["status", "paid", "created"]
    search_fields = ["id", "first_name", "last_name", "email", "phone"]
    date_hierarchy = "created"
    inlines = [OrderItemInline]
    readonly_fields = ["created", "updated", "paid"]

    @admin.display(description="Сумма, BYN")
    def get_total_cost(self, obj):
        return obj.get_total_cost()

    def save_model(self, request, obj, form, change):
        """ФТ-11: письмо покупателю при смене статуса заказа."""
        old_status = None
        if change and obj.pk:
            old_status = Order.objects.filter(pk=obj.pk).values_list(
                "status", flat=True).first()
        super().save_model(request, obj, form, change)
        if change and old_status and old_status != obj.status:
            send_mail(
                f"Заказ №{obj.id}: изменение статуса",
                f"Статус заказа №{obj.id} изменён на «{obj.get_status_display()}».",
                settings.DEFAULT_FROM_EMAIL, [obj.email])
