from .models import Category

def menu_categories(request):
    categories = Category.objects.filter(is_active=True).order_by('order')[:8]
    return {
        'menu_categories': categories
    }