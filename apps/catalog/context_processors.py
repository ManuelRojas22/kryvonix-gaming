"""
Context processors for VEXOR GAMING Catalog app.
"""
from django.core.cache import cache
from .models import Category


def categories(request):
    """Add active categories to all templates for navbar (cached)."""
    nav_categories = cache.get('nav_categories')
    if nav_categories is None:
        nav_categories = list(
            Category.objects.filter(is_active=True).order_by('order', 'name')[:8]
        )
        cache.set('nav_categories', nav_categories, 300)  # 5 minutes
    return {
        'nav_categories': nav_categories,
    }
