from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('menu/category/<int:category_id>/', views.category_detail, name='category_detail'),
    path('menu/item/<int:item_id>/', views.menu_item_detail, name='menu_item_detail'),
    path('about/', views.about, name='about'),
]