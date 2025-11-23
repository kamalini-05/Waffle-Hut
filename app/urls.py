from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),
    path('order/', views.order, name='order'),  # ✅ This line is important
    path('thankyou/', views.thankyou, name='thankyou'),
    path('add-to-cart/<str:item_key>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('clear-cart/', views.clear_cart, name='clear_cart'),
]
