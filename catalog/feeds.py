"""Глава 3: RSS-лента → лента новинок и поступлений (ЛР3 ФТ-6, ФТ-7)."""
from django.contrib.syndication.views import Feed
from django.urls import reverse_lazy

from .models import Book


class LatestBooksFeed(Feed):
    title = "КнигаМаг — новинки и поступления"
    link = reverse_lazy("catalog:book_list")
    description = "Новые книги в каталоге «КнигаМаг»"

    def items(self):
        return Book.published.order_by("-publish")[:10]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return f"{item.author}; {item.publisher}. {item.description[:200]}"

    def item_link(self, item):
        return item.get_absolute_url()
