from django.urls import path
from .views_api import (CategoryListCreateView, CategoryDetailView,
                        MenuItemListView, MenuItemDetailView, MenuItemCreateView,
                        MenuItemUpdateView, MenuItemDeleteView,
                        ReviewListCreateView, ReviewDetailView)

urlpatterns = [
    # Categories API
    path('categories/', CategoryListCreateView.as_view(), name='category-list'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category-detail'),

    # Menu Items API
    path('menu/', MenuItemListView.as_view(), name='menu-item-list'),
    path('menu/<int:pk>/', MenuItemDetailView.as_view(), name='menu-item-detail'),
    path('menu/create/', MenuItemCreateView.as_view(), name='menu-item-create'),
    path('menu/<int:pk>/update/', MenuItemUpdateView.as_view(), name='menu-item-update'),
    path('menu/<int:pk>/delete/', MenuItemDeleteView.as_view(), name='menu-item-delete'),

    # Reviews API
    path('reviews/', ReviewListCreateView.as_view(), name='review-list'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),
]