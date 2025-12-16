from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=200, db_index=True, verbose_name="Nazwa kategorii")
    slug = models.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'kategoria'
        verbose_name_plural = 'kategorie'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_list_by_category', args=[self.slug])

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, verbose_name="Kategoria")
    name = models.CharField(max_length=200, db_index=True, verbose_name="Tytuł książki")
    slug = models.SlugField(max_length=200, db_index=True)
    author = models.CharField(max_length=200, blank=True, verbose_name="Autor")
    publish_year = models.PositiveIntegerField(blank=True, null=True, verbose_name="Rok wydania")
    image = models.ImageField(upload_to='products/%Y/%m/%d', blank=True, verbose_name="Okładka")
    description = models.TextField(blank=True, verbose_name="Opis")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Cena")
    available = models.BooleanField(default=True, verbose_name="Dostępny")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'książka'
        verbose_name_plural = 'książki'
        index_together = (('id', 'slug'),)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_detail', args=[self.id, self.slug])