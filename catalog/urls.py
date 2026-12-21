from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.BookListView.as_view(), name="book_list"),
    path("new/", views.NewBooksView.as_view(), name="book_new"),
    path("tag/<slug:tag_slug>/", views.BookListView.as_view(), name="book_list_by_tag"),
    # глава 2: ЧПУ «дата поступления + слаг книги»
    path("<int:year>/<int:month>/<int:day>/<slug:slug>/",
         views.BookDetailView.as_view(), name="book_detail"),
    path("<int:book_id>/review/", views.review_create, name="review_create"),
    path("<int:book_id>/recommend/", views.recommend_book, name="recommend_book"),
    path("subscribe/", views.subscribe, name="subscribe"),
    path("search/", views.book_search, name="book_search"),
]
