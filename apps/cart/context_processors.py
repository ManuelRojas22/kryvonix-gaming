"""
Context processors for VEXOR GAMING Cart app.
"""
from django.core.cache import cache
from .utils import get_cart


def cart(request):
    """Add cart info to all templates (cached per user/session)."""
    # Build a cache key based on user or session
    if request.user.is_authenticated:
        cache_key = f'cart_context_user_{request.user.id}'
    else:
        session_key = request.session.session_key or 'anonymous'
        cache_key = f'cart_context_session_{session_key}'

    cart_data = cache.get(cache_key)
    if cart_data is None:
        cart = get_cart(request)
        cart_data = {
            'cart': cart,
            'cart_count': cart.item_count if cart else 0,
            'cart_total': cart.total_price if cart else 0,
        }
        # Cache for 1 minute (cart changes frequently)
        cache.set(cache_key, cart_data, 60)

    return cart_data
