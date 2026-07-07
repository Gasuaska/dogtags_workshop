from django.db import models

from .choises import (ANIMAL_CHOICES, SHAPE_CHOICES, MATERIAL_CHOICES,
                     STATUS_CHIOCES)


class City(models.Model):
    name = models.CharField(
        verbose_name='Имя города',
        max_length=64,
    )

    lat = models.FloatField(
        verbose_name='Широта',
        blank=True,
        null=True,)

    lon = models.FloatField(
        verbose_name='Долгота',
        blank=True,
        null=True,)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'город'
        verbose_name_plural = 'города'
        ordering = ('name',)


class Order(models.Model):
    created_at = models.DateTimeField(
        verbose_name='Дата и время создания',
        auto_now_add=True,
    )

    pet_name = models.CharField(
        verbose_name='Имя питомца',
        null=True,
        blank=True,
        max_length=64,
    )

    animal_type = models.CharField(
        verbose_name='Вид животного',
        choices=ANIMAL_CHOICES,
        default='dog',
        max_length=64,
    )

    breed = models.CharField(
        max_length=64,
        verbose_name='Порода',
        null=True,
        blank=True,
    )

    shape = models.CharField(
        verbose_name='Форма адресника',
        choices=SHAPE_CHOICES,
        default='32mm',
        max_length=64,
    )

    material = models.CharField(
        verbose_name='Материал адресника',
        choices=MATERIAL_CHOICES,
        default='brass',
        max_length=64,
    )

    phone_numbers_stamping = models.CharField(
        max_length=64,
        verbose_name='Номер телефона',
        help_text='Номер(а) телефона для чеканки')

    status = models.CharField(
        verbose_name='Статус заказа',
        choices=STATUS_CHIOCES,
        default='in_progress',
        max_length=64,)

    description = models.TextField(
        verbose_name='Описание заказа',
        null=True,
        blank=True,
    )

    notes = models.TextField(
        verbose_name='Заметки',
        blank=True,
    )

    order_source = models.CharField(
        verbose_name='Источник заказа',
        max_length=64,
    )

    customer_name = models.CharField(
        verbose_name='Имя заказчика',
        max_length=64,
        null=True,
        blank=True,
    )

    phone_numbers_sending = models.CharField(
        max_length=64,
        verbose_name='Номер телефона для отправки',
        null=True,
        blank=True,
    )

    city = models.ForeignKey(
        City,
        verbose_name='Город',
        on_delete=models.PROTECT,
        blank=True,
        null=True,
    )

    pickup_point = models.CharField(
        verbose_name='Пункт выдачи',
        max_length=64,
        null=True,
        blank=True,
    )

    result_photo = models.ImageField(
        verbose_name='Фотография результата',
        null=True,
        blank=True,
    )

    show_on_map = models.BooleanField(
        verbose_name='Показывать на карте',
        default=True,
    )

    class Meta:
        verbose_name = 'заказ'
        verbose_name_plural = 'заказы'

    def __str__(self):
            return f'{self.created_at} - {self.pet_name}'


class Message(models.Model):
    contact = models.CharField(
        max_length=64,
        verbose_name='Контакты для связи'
    )

    details = models.TextField(
        verbose_name='Детали заказа'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
    )

    is_processed = models.BooleanField(
        default=False,
        verbose_name='Обработано',
    )

    class Meta:
        ordering = ('-created_at',)


class Paracord(models.Model):
    color = models.CharField(
        verbose_name = 'Цвет',
        max_length=64,
    )

    description = models.CharField(
        verbose_name='Описание',
        max_length=128,
    )
    
    photo = models.ImageField(
        verbose_name='Фотография',
        null=True,
        blank=True,
    )