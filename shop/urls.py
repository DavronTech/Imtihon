from django.urls import path
from .views import *

urlpatterns = [

    path('', home, name='home'),
    path('categories/',category_list,name='category-list'),
    path('categories/create/',category_create,name='category-create'),
    path( 'categories/update/<int:pk>/',category_update,name='category-update'),
    path('categories/delete/<int:pk>/',category_delete,name='category-delete'),
    path('products/',product_list,name='product-list'),
    path('products/<int:pk>/',product_detail,name='product-detail'),
    path('products/create/',product_create,name='product-create'),
    path('products/update/<int:pk>/',product_update,name='product-update' ),
    path('products/delete/<int:pk>/',product_delete,name='product-delete'),
]