"""Глава 3: карта сайта каталога книг (ЛР2 — навигационная модель)."""
from django.contrib.sitemaps import Sitemap

from .models import Book


class BookSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Book.published.all()

    def lastmod(self, obj):
        return obj.updated
