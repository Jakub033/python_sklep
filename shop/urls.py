# shop/urls.py
from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # Strona główna (lista wszystkich książek)
    path('', views.product_list, name='product_list'),

    # Lista książek filtrowana po kategorii
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),

    # Szczegóły konkretnej książki
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
]