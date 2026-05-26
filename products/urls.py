from django.urls import path

from products import views

app_name = 'products'

urlpatterns = [
    path('', views.HomeListView.as_view(), name='home'),
    path('detail/<int:pk>/', views.ProductDetailView.as_view(), name='detail'),
    path('shop/', views.ProductListView.as_view(), name='shop'),

    path('wishlist/', views.wishlist_list, name='wishlist-list'),
    path('wishlist/<int:pk>/', views.create_wishlist, name='wishlist-create'),
    path('wishlist/<int:pk>/delete/', views.delete_wishlist, name='wishlist-delete'),

    path('cart/', views.cart_list, name='cart-list'),
    path('cart/<int:pk>/', views.create_cart, name='cart-create'),
    path('cart/<int:pk>/delete/', views.delete_cart, name='cart-delete'),
]