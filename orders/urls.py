from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.order_create, name='order_create'),
    path('my-orders/', views.user_orders, name='user_orders'),
    path('cancel/<int:order_id>/', views.order_cancel, name='order_cancel'),
    path('pay/<int:order_id>/', views.order_pay, name='order_pay'),
    path('payment/<int:order_id>/', views.payment, name='payment'),
    path('payment-success/<int:order_id>/', views.payment_process, name='payment_process'),
]