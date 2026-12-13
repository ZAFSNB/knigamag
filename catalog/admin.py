"""Глава 1: административный сайт; ЛР3 ФТ-10 — управление каталогом."""
from django.contrib import admin
from django.utils.html import format_html

from .models import Author, Book, Publisher, Review, Subscription, Topic


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "publisher", "topic", "price",
                    "stock", "status", "publish", "cover_preview"]
    list_filter = ["status", "topic", "publisher", "publish"]
    search_fields = ["title", "description", "author__last_name"]
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "publish"
    ordering = ["-publish"]
    show_facets = admin.ShowFacets.ALWAYS       # глава 1: facet counts
    raw_id_fields = ["author"]
    readonly_fields = ["created", "updated"]

    def cover_preview(self, obj):
        return format_html("<span>{}</span>", obj.cover_alt()) if obj.cover else "—"
    cover_preview.short_description = "Alt обложки"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["book", "name", "rating", "created", "active"]
    list_filter = ["active", "created", "rating"]
    search_fields = ["name", "email", "body"]
    actions = ["approve"]

    @admin.action(description="Опубликовать выбранные отзывы")
    def approve(self, request, queryset):
        queryset.update(active=True)


admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Topic)
admin.site.register(Subscription)
