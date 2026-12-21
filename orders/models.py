"""Заказ и позиции заказа (ЛР3 ERD/ORD: orders_order, orders_orderitem)."""
from django.db import models

from catalog.models import Book


class Order(models.Model):
    """ЛР3 ФТ-4/ФТ-5: заказ без регистрации, статусы для менеджера (ФТ-8)."""
    class Status(models.TextChoices):
        NEW = "NW", "Оформлен"
        PAID = "PD", "Оплачен"
        PROCESSING = "PR", "В обработке"
        SHIPPED = "SH", "Отправлен"
        DELIVERED = "DL", "Доставлен"
        CANCELLED = "CN", "Отменён"

    first_name = models.CharField("Имя", max_length=80)
    last_name = models.CharField("Фамилия", max_length=80)
    email = models.EmailField("E-mail")
    phone = models.CharField("Телефон", max_length=30)
    address = models.CharField("Адрес доставки", max_length=255)
    city = models.CharField("Город", max_length=80, default="Минск")
    postal_code = models.CharField("Индекс", max_length=20, blank=True)
    comment = models.TextField("Комментарий к заказу", blank=True)
    created = models.DateTimeField("Создан", auto_now_add=True)
    updated = models.DateTimeField("Обновлён", auto_now=True)
    status = models.CharField("Статус", max_length=2, choices=Status.choices,
                              default=Status.NEW)
    # НФТ-3: платёжные данные не хранятся; фиксируется только факт имитации оплаты
    paid = models.BooleanField("Оплата подтверждена (имитация)", default=False)

    class Meta:
        ordering = ["-created"]
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        return f"Заказ №{self.id} от {self.first_name} {self.last_name}"

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())

    def get_status_display_ru(self):
        return self.get_status_display()


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE,
                              related_name="items", verbose_name="Заказ")
    book = models.ForeignKey(Book, on_delete=models.PROTECT,
                             related_name="order_items", verbose_name="Книга")
    price = models.DecimalField("Цена на момент заказа", max_digits=9,
                                decimal_places=2)
    quantity = models.PositiveIntegerField("Количество", default=1)

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"

    def __str__(self):
        return f"{self.book.title} × {self.quantity}"

    def get_cost(self):
        return self.price * self.quantity
