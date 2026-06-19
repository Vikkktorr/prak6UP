from django.db import models
from django.contrib.auth.models import User

MAX_LENGTH = 255


class Category(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Brand(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    country = models.CharField(max_length = MAX_LENGTH, verbose_name = "Страна")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")
    photo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name="Логотип")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"


class FishType(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Вид рыбы"
        verbose_name_plural = "Виды рыб"


class Product(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")
    price = models.FloatField(verbose_name="Цена")
    in_stock = models.BooleanField(default=True, verbose_name="В наличии")
    photo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name="Изображение")
    create_date = models.DateTimeField(auto_now_add=True, verbose_name = "Дата добавления на сайт")

    category = models.ForeignKey(Category, on_delete = models.PROTECT, verbose_name='Категория')
    brand = models.ForeignKey(Brand, on_delete = models.PROTECT, verbose_name='Бренд')
    fish_types = models.ManyToManyField(FishType, verbose_name='Виды рыбы')
    suppliers = models.ManyToManyField('Supplier', verbose_name='Поставщики')

    def __str__(self):
        return f"{self.name} ({self.price} руб.)"

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class Supplier(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    phone = models.CharField(max_length = MAX_LENGTH, verbose_name = "Телефон")
    email = models.EmailField(null = True, blank = True, verbose_name = "Email")
    address = models.CharField(max_length = MAX_LENGTH, null = True, blank = True, verbose_name = "Адрес")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Поставщик"
        verbose_name_plural = "Поставщики"


class Order(models.Model):
    SHOP = "SH"
    COURIER = "CR"
    PICKUPPOINT = "PP"
    TYPE_DELIVERY = [
        (SHOP, 'Вывоз из магазина'),
        (COURIER, 'Курьер'),
        (PICKUPPOINT, 'Пункт выдачи заказов'),
    ]

    user = models.ForeignKey(User, on_delete = models.CASCADE, verbose_name='Покупатель')
    delivery_type = models.CharField(max_length=2, choices=TYPE_DELIVERY, default=SHOP, verbose_name='Способ доставки')
    delivery_address = models.CharField(max_length = MAX_LENGTH, default='', verbose_name='Адрес доставки')
    comment = models.CharField(max_length = MAX_LENGTH, blank=True, null=True, verbose_name='Комментарий к заказу')
    status = models.CharField(max_length = MAX_LENGTH, default="Новый", verbose_name="Статус")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name = "Дата заказа")
    products = models.ManyToManyField(Product, through='Pos_order', verbose_name='Товары')

    def __str__(self):
        return f"Заказ №{self.pk} — {self.user}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


class Pos_order(models.Model):
    order = models.ForeignKey(Order, on_delete = models.CASCADE, related_name='positions', verbose_name='Заказ')
    product = models.ForeignKey(Product, on_delete = models.PROTECT, verbose_name='Товар')
    count = models.PositiveIntegerField(default=1, verbose_name="Количество")
    discount = models.PositiveIntegerField(default=0, verbose_name="Скидка на позицию")

    def __str__(self):
        return f"{self.product.name} ({self.count} шт.)"

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказов"


class Promotion(models.Model):
    title = models.CharField(max_length = MAX_LENGTH, verbose_name = "Название")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")
    discount_percent = models.PositiveIntegerField(default=0, verbose_name="Скидка, %")
    start_date = models.DateField(null = True, blank = True, verbose_name = "Дата начала")
    end_date = models.DateField(null = True, blank = True, verbose_name = "Дата окончания")
    products = models.ManyToManyField(Product, verbose_name='Товары')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Акция"
        verbose_name_plural = "Акции"


class Store(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Название")
    city = models.CharField(max_length = MAX_LENGTH, verbose_name = "Город")
    address = models.CharField(max_length = MAX_LENGTH, verbose_name = "Адрес")
    phone = models.CharField(max_length = MAX_LENGTH, verbose_name = "Телефон")
    work_hours = models.CharField(max_length = MAX_LENGTH, null = True, blank = True, verbose_name = "Часы работы")

    def __str__(self):
        return f"{self.name} ({self.city})"

    class Meta:
        verbose_name = "Точка продаж"
        verbose_name_plural = "Точки продаж"
