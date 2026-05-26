from django.db import models
from django.utils.translation import gettext_lazy as _

from users.models import UserModel


class CategoryModel(models.Model):
    image = models.ImageField(upload_to='images/', null=True, blank=True, verbose_name=_('image'))
    name = models.CharField(max_length=100, verbose_name=_('name'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Category')
        verbose_name_plural = _('Categories')


class BrandModel(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('name'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Brand')
        verbose_name_plural = _('Brands')


class ColorModel(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('name'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Color')
        verbose_name_plural = _('Colors')


class SizeModel(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('name'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Size')
        verbose_name_plural = _('Sizes')


class ProductModel(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('name'))
    category = models.ForeignKey(
        CategoryModel,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name=_('category'),
    )
    brand = models.ForeignKey(
        BrandModel,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name=_('brand'),
    )
    colors = models.ManyToManyField(
        ColorModel,
        related_name='products',
        verbose_name=_('colors'),
    )
    sizes = models.ManyToManyField(
        SizeModel,
        related_name='products',
        verbose_name=_('sizes'),
    )
    image = models.ImageField(upload_to='product_images/', null=True, blank=True, verbose_name=_('image'))
    short_description = models.CharField(max_length=255, verbose_name=_('short description'))
    long_description = models.TextField(verbose_name=_('long description'))
    price = models.FloatField(verbose_name=_('price'))
    discount = models.IntegerField(default=0, verbose_name=_('discount'))

    wishlist = models.ManyToManyField(
        UserModel,
        related_name='wishlist',
        blank=True,
        verbose_name=_('wishlist'),
    )
    cart = models.ManyToManyField(
        UserModel,
        related_name='cart',
        blank=True,
        verbose_name=_('cart'),
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Product')
        verbose_name_plural = _('Products')

    def get_price(self):
        if self.discount:
            return self.price - self.price / 100 * self.discount
        return self.price

    def is_discount(self):
        return True if self.discount else False
