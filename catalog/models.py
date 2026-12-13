"""Глава 1 — модели данных; ЛР1 (8 объектов), ЛР3 (ERD/ORD на 13 таблиц),
ЛР6 P5 «Сообщить о поступлении», ЛР3 ФТ-6 «Скоро в продаже»."""
from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify
from taggit.managers import TaggableManager


class PublishedManager(models.Manager):
    """Глава 1: пользовательский менеджер (аналог published() в книге)."""
    def get_queryset(self):
        return super().get_queryset().filter(status=Book.Status.AVAILABLE)

    def available(self):
        return self.get_queryset().filter(stock__gt=0)


class Author(models.Model):
    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    bio = models.TextField("Биография", blank=True)

    class Meta:
        ordering = ["last_name", "first_name"]
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Publisher(models.Model):
    name = models.CharField("Название", max_length=200, unique=True)
    address = models.CharField("Адрес", max_length=255, blank=True)
    contacts = models.CharField("Контакты", max_length=255, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"

    def __str__(self):
        return self.name


class Topic(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)
    slug = models.SlugField("Слаг", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Тематика"
        verbose_name_plural = "Тематики"

    def __str__(self):
        return self.name


class Book(models.Model):
    class Status(models.TextChoices):
        DRAFT = "DF", "Скрыта"
        AVAILABLE = "AV", "В наличии"
        OUT_OF_STOCK = "OS", "Нет в наличии"
        PREORDER = "PO", "Скоро в продаже"

    title = models.CharField("Название", max_length=250)
    slug = models.SlugField("Слаг", max_length=250, unique_for_date="publish")
    author = models.ForeignKey(Author, on_delete=models.CASCADE,
                               related_name="books", verbose_name="Автор")
    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT,
                                  related_name="books", verbose_name="Издательство")
    topic = models.ForeignKey(Topic, on_delete=models.PROTECT,
                              related_name="books", verbose_name="Тематика")
    description = models.TextField("Описание", blank=True)
    cover = models.ImageField("Обложка", upload_to="covers/", blank=True)
    price = models.DecimalField("Цена", max_digits=9, decimal_places=2, default=0)
    stock = models.PositiveIntegerField("Остаток", default=0)
    rating = models.DecimalField("Рейтинг", max_digits=3, decimal_places=2, default=0)
    publish = models.DateTimeField("Дата поступления", default=timezone.now)
    created = models.DateTimeField("Создана", auto_now_add=True)
    updated = models.DateTimeField("Обновлена", auto_now=True)
    status = models.CharField("Статус", max_length=2,
                              choices=Status.choices, default=Status.DRAFT)
    tags = TaggableManager(verbose_name="Теги", blank=True)

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        ordering = ["-publish"]
        indexes = [models.Index(fields=["-publish"]), models.Index(fields=["slug"])]
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        """Глава 2: канонический URL, глава 2: ЧПУ с датой поступления."""
        return reverse("catalog:book_detail", args=[
            self.publish.year,
            self.publish.strftime("%m"),
            self.publish.strftime("%d"),
            self.slug,
        ])

    def cover_alt(self):
        """ЛР6 P7: альтернативный текст обложки."""
        return f"Обложка книги «{self.title}»"


class Review(models.Model):
    """Глава 2: система комментариев → отзывы (ЛР3 ФТ-9, US-7)."""
    book = models.ForeignKey(Book, on_delete=models.CASCADE,
                             related_name="reviews", verbose_name="Книга")
    name = models.CharField("Имя", max_length=80)
    email = models.EmailField("E-mail")
    body = models.TextField("Текст отзыва")
    rating = models.PositiveSmallIntegerField("Оценка", default=5)
    created = models.DateTimeField("Создан", auto_now_add=True)
    active = models.BooleanField("Опубликован", default=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"Отзыв от {self.name} на «{self.book.title}»"


class Subscription(models.Model):
    """ЛР1: подписка на новости издательств; ЛР6 P5: уведомление о поступлении."""
    email = models.EmailField("E-mail")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE,
                                  related_name="subscriptions", blank=True, null=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE,
                             related_name="subscriptions", blank=True, null=True)
    created = models.DateTimeField("Создана", auto_now_add=True)

    class Meta:
        verbose_name = "Подписка"
        verbose_name_plural = "Подписки"

    def __str__(self):
        return self.email
