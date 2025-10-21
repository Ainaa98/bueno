import django_filters
from .models import MenuItem

class MenuItemFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name="price", lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr='lte')
    category = django_filters.CharFilter(field_name='category__name')
    is_popular = django_filters.BooleanFilter(field_name='is_popular')

    class Meta:
        model = MenuItem
        fields = ['category', 'min_price', 'max_price', 'is_popular']