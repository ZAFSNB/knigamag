"""Глава 2: формы, ModelForm, отправка писем; глава 3: форма поиска."""
from django import forms

from .models import Review, Subscription


class EmailBookForm(forms.Form):
    """Рекомендовать книгу по e-mail (аналог recommending posts by e-mail)."""
    name = forms.CharField(max_length=60, label="Ваше имя")
    to = forms.EmailField(label="E-mail получателя")
    comments = forms.CharField(required=False, widget=forms.Textarea,
                               label="Комментарий")


class ReviewForm(forms.ModelForm):
    """Отзыв и оценка книги (ЛР3 ФТ-9)."""
    class Meta:
        model = Review
        fields = ["name", "email", "body", "rating"]
        labels = {"body": "Текст отзыва", "rating": "Оценка (1–5)"}
        widgets = {"body": forms.Textarea(attrs={"rows": 4})}


class SearchForm(forms.Form):
    query = forms.CharField(
        label="Поиск книги",
        widget=forms.TextInput(attrs={
            "placeholder": "Название, автор, тематика, издательство",
            "aria-describedby": "search-hint",
        }))
    # ЛР6 P4: подсказка о минимальной длине запроса
    hint = "Введите не менее 2 символов"


class SubscriptionForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = ["email", "book"]
