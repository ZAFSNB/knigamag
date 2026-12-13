"""Глава 3: пользовательские теги и фильтры шаблонов."""
import markdown as md
from django import template
from django.db.models import Count
from django.utils.safestring import mark_safe

from catalog.models import Book, Review, Topic

register = template.Library()


@register.simple_tag
def total_books():
    """Простой тег: число книг в каталоге."""
    return Book.published.count()


@register.simple_tag
def total_topics():
    return Topic.objects.count()


@register.inclusion_tag("catalog/tags/latest_reviews.html")
def show_latest_reviews(count=4):
    """Inclusion-тег: последние отзывы (ЛР5, S3)."""
    return {"latest_reviews": Review.objects.filter(active=True)
            .select_related("book")[:count]}


@register.simple_tag
def get_most_commented_books(count=4):
    """Тег, возвращающий QuerySet: самые обсуждаемые книги."""
    return (Book.published.annotate(total_reviews=Count("reviews"))
            .order_by("-total_reviews")[:count])


@register.filter(name="markdown")
def markdown_filter(text):
    """Фильтр с поддержкой Markdown для аннотации книги."""
    return mark_safe(md.markdown(text or ""))
