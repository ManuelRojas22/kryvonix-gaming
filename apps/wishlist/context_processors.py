"""
Context processors for VEXOR GAMING Wishlist app.
"""
from django.core.cache import cache
from .utils import get_wishlist


def wishlist(request):
    """Add wishlist info to all templates (cached per user)."""
    if request.user.is_authenticated:
        cache_key = f'wishlist_context_user_{request.user.id}'
        wishlist_data = cache.get(cache_key)
        if wishlist_data is None:
            wl = get_wishlist(request)
            wishlist_data = {
                'wishlist': wl,
                'wishlist_count': wl.item_count if wl else 0,
            }
            # Cache for 5 minutes
            cache.set(cache_key, wishlist_data, 300)
        return wishlist_data

    return {
        'wishlist': None,
        'wishlist_count': 0,
    }
