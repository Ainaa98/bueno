from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Category, MenuItem


def index(request):
    # Получаем популярные блюда и категории для главной страницы
    popular_items = MenuItem.objects.filter(
        is_available=True,
        is_popular=True
    )[:6]

    categories = Category.objects.filter(
        is_active=True
    ).prefetch_related('menu_items')[:4]

    context = {
        'popular_items': popular_items,
        'categories': categories,
    }
    return render(request, 'index.html', context)


def menu(request):
    # Получаем все активные категории с их блюдами
    categories = Category.objects.filter(
        is_active=True
    ).prefetch_related('menu_items').order_by('order')

    # Получаем все доступные блюда для общего списка
    all_items = MenuItem.objects.filter(
        is_available=True
    ).select_related('category').order_by('category__order', 'name')

    # Пагинация
    paginator = Paginator(all_items, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': categories,
        'page_obj': page_obj,
        'all_items': all_items,
    }
    return render(request, 'menu.html', context)


def about(request):
    return render(request, 'about.html')


def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id, is_active=True)
    items = MenuItem.objects.filter(
        category=category,
        is_available=True
    ).order_by('name')

    context = {
        'category': category,
        'items': items,
    }
    return render(request, 'category_detail.html', context)


def menu_item_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id, is_available=True)
    related_items = MenuItem.objects.filter(
        category=item.category,
        is_available=True
    ).exclude(id=item.id)[:4]

    context = {
        'item': item,
        'related_items': related_items,
    }
    return render(request, 'menu_item_detail.html', context)