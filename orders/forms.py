"""Форма оформления заказа без регистрации (ЛР3 ФТ-5, US-3, НФТ-4)."""
from django import forms

from .models import Order


class OrderCreateForm(forms.ModelForm):
    """US-3: гость указывает только контакт и адрес (не более 2 экранов)."""
    class Meta:
        model = Order
        fields = ["first_name", "last_name", "email", "phone", "address",
                  "city", "postal_code", "comment"]
        labels = {
            "first_name": "Имя",
            "last_name": "Фамилия",
            "email": "E-mail для уведомлений",
            "phone": "Телефон",
            "address": "Адрес доставки",
            "city": "Город",
            "postal_code": "Индекс",
            "comment": "Комментарий к заказу",
        }
        widgets = {
            "comment": forms.Textarea(attrs={"rows": 3}),
            "address": forms.TextInput(attrs={"autocomplete": "street-address"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel"}),
        }
