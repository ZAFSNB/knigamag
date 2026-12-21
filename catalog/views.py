"""Глава 1: list/detail views; глава 2: CBV, пагинация, письма, отзывы;
глава 3: похожие книги, полнотекстовый поиск PostgreSQL."""
from django.conf import settings
from django.contrib.postgres.search import (SearchQuery, SearchRank,
                                           SearchVector, TrigramSimilarity)
from django.core.mail import send_mail
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import DetailView, ListView
from taggit.models import Tag

from .forms import EmailBookForm, ReviewForm, SearchForm, SubscriptionForm
from .models import Book, Review, Subscription, Topic


# ---------------------------------------------- глава 1: функциональные представления
def book_list_function(request, tag_slug=None):
    """Упражнение главы 1 сохранено; в маршрутах используется CBV из главы 2."""
    books = Book.published.select_related("author", "publisher", "topic")
    tag = None
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        books = books.filter(tags__in=[tag])
    paginator = Paginator(books, settings.PAGINATION_DEFAULT)
    page_number = request.GET.get("page", 1)
    try:
        page = paginator.page(page_number)
    except PageNotAnInteger:                 # глава 2: обработка ошибок пагинации
        page = paginator.page(1)
    except EmptyPage:
        page = paginator.page(paginator.num_pages)
    return render(request, "catalog/book/list.html",
                  {"books": page.object_list, "page": page, "tag": tag})


def book_detail_function(request, year, month, day, slug):
    book = get_object_or_404(Book, slug=slug, status=Book.Status.AVAILABLE,
                             publish__year=year, publish__month=month,
                             publish__day=day)
    return render(request, "catalog/book/detail.html", {"book": book})


# ---------------------------------------------- глава 2: class-based views
class BookListView(ListView):
    queryset = Book.published.select_related("author", "publisher", "topic")
    context_object_name = "books"
    paginate_by = settings.PAGINATION_DEFAULT
    template_name = "catalog/book/list.html"

    def get_queryset(self):
        qs = super().get_queryset()
        tag_slug = self.kwargs.get("tag_slug")
        if tag_slug:
            self.tag = get_object_or_404(Tag, slug=tag_slug)
            qs = qs.filter(tags__in=[self.tag])
        topic = self.request.GET.get("topic")
        if topic:
            qs = qs.filter(topic__slug=topic)
        sort = self.request.GET.get("sort")
        if sort in ("price", "-price", "rating", "-rating", "publish", "-publish"):
            qs = qs.order_by(sort)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["tag"] = getattr(self, "tag", None)
        ctx["topics"] = Topic.objects.all()
        return ctx


class NewBooksView(BookListView):
    """ЛР3 ФТ-6/ФТ-7: HTML-страница новинок — аналог RSS-ленты, но с ЧПУ и пагинацией."""

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.order_by("-publish")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Новинки"
        return ctx


class BookDetailView(DetailView):
    model = Book
    context_object_name = "book"
    template_name = "catalog/book/detail.html"

    def get_queryset(self):
        return Book.published.select_related("author", "publisher", "topic")

    def get_object(self, queryset=None):
        return get_object_or_404(self.get_queryset(),
                                 publish__year=self.kwargs["year"],
                                 publish__month=self.kwargs["month"],
                                 publish__day=self.kwargs["day"],
                                 slug=self.kwargs["slug"])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        book = self.object
        ctx["reviews"] = book.reviews.filter(active=True)
        ctx["review_form"] = ReviewForm()
        ctx["email_form"] = EmailBookForm()
        # глава 3: похожие книги по совпадению тегов (сложный QuerySet)
        book_tags_ids = book.tags.values_list("id", flat=True)
        ctx["similar_books"] = (Book.published.filter(tags__in=book_tags_ids)
                                .exclude(id=book.id)
                                .annotate(same_tags=Count("tags"))
                                .order_by("-same_tags", "-publish")[:4])
        return ctx


@require_POST
def review_create(request, book_id):
    """Глава 2: обработка ModelForm в представлении."""
    book = get_object_or_404(Book, id=book_id, status=Book.Status.AVAILABLE)
    form = ReviewForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.book = book
        review.save()
        # ЛР3 ФТ-9: пересчёт рейтинга книги
        agg = book.reviews.filter(active=True).aggregate(
            avg=Avg("rating"))
        if agg["avg"]:
            book.rating = round(agg["avg"], 2)
            book.save(update_fields=["rating"])
        return redirect(book.get_absolute_url())
    return render(request, "catalog/book/detail.html",
                  {"book": book, "review_form": form,
                   "reviews": book.reviews.filter(active=True)})


def recommend_book(request, book_id):
    """Глава 2: формы + отправка писем; ЛР1 US-4, ЛР3 ФТ-7."""
    book = get_object_or_404(Book, id=book_id, status=Book.Status.AVAILABLE)
    sent = False
    if request.method == "POST":
        form = EmailBookForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            book_url = request.build_absolute_uri(book.get_absolute_url())
            subject = f"{cd['name']} рекомендует книгу «{book.title}»"
            message = (f"Книга «{book.title}»: {book_url}\n\n"
                       f"Комментарий: {cd['comments'] or '—'}")
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [cd["to"]])
            sent = True
    else:
        form = EmailBookForm()
    return render(request, "catalog/book/recommend.html",
                  {"book": book, "form": form, "sent": sent})


@require_POST
def subscribe(request):
    """ЛР6 P5: «Сообщить о поступлении»; ЛР1: подписка на новости издательств."""
    form = SubscriptionForm(request.POST)
    if form.is_valid():
        form.save()
    return redirect("catalog:book_list")


# ---------------------------------------------- глава 3: полнотекстовый поиск
def book_search(request):
    """PostgreSQL: SearchVector/SearchQuery/SearchRank, веса, триграммы.
    ЛР3 ФТ-1 (поиск по названию, автору, тематике, издательству), НФТ-1 (<= 2 с),
    ЛР6 P4 (подсказка при вводе одного символа)."""
    form = SearchForm(request.GET or None)
    query = None
    results = []
    hint = ""
    if form.is_valid():
        query = form.cleaned_data["query"].strip()
        if len(query) < 2:
            hint = SearchForm.hint
        else:
            # веса: название > автор > тематика > описание (глава 3)
            vector = (SearchVector("title", weight="A")
                      + SearchVector("author__last_name", weight="B")
                      + SearchVector("topic__name", weight="B")
                      + SearchVector("publisher__name", weight="C")
                      + SearchVector("description", weight="D"))
            search_query = SearchQuery(query)
            results = (Book.published.annotate(
                            search=vector, rank=SearchRank(vector, search_query),
                            similarity=TrigramSimilarity("title", query))
                       .filter(search=search_query)
                       .order_by("-rank", "-similarity"))
            if not results.exists():
                # триграммы для опечаток в названии (ЛР1, сценарий O2)
                results = (Book.published.annotate(
                               similarity=TrigramSimilarity("title", query))
                           .filter(similarity__gt=0.1)
                           .order_by("-similarity"))
    return render(request, "catalog/book/search.html",
                  {"form": form, "query": query, "results": results, "hint": hint})
