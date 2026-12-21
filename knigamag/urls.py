from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from catalog.feeds import LatestBooksFeed
from catalog.sitemaps import BookSitemap

sitemaps = {"books": BookSitemap}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("catalog.urls", namespace="catalog")),
    # вторая итерация (ЛР1–6): корзина и оформление заказа
    path("", include("orders.urls", namespace="orders")),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps},
         name="django.contrib.sitemaps.views.sitemap"),
    path("feed/", LatestBooksFeed(), name="book_feed"),
]
