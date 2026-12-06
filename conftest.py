"""
Fixtures compartidas para todas las pruebas del proyecto VEXOR GAMING.
"""
import pytest
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import Client
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


@pytest.fixture
def api_client():
    """Cliente de prueba sin autenticar."""
    return Client()


@pytest.fixture
def staff_user():
    """Usuario con permisos de staff."""
    return User.objects.create_user(
        email='staff@example.com',
        username='staff_user',
        password='StaffPass123!',
        first_name='Staff',
        last_name='Usuario',
        is_staff=True,
        is_superuser=False,
    )


@pytest.fixture
def superuser():
    """Superusuario completo."""
    return User.objects.create_superuser(
        email='admin@example.com',
        username='admin',
        password='AdminPass123!',
    )


@pytest.fixture
def regular_user():
    """Usuario normal sin permisos de staff."""
    return User.objects.create_user(
        email='user@example.com',
        username='regular_user',
        password='UserPass123!',
        first_name='Usuario',
        last_name='Regular',
    )


@pytest.fixture
def authenticated_client(api_client, regular_user):
    """Cliente autenticado como usuario normal."""
    api_client.login(username='regular_user', password='UserPass123!')
    return api_client


@pytest.fixture
def staff_client(api_client, staff_user):
    """Cliente autenticado como staff."""
    api_client.login(username='staff_user', password='StaffPass123!')
    return api_client


@pytest.fixture
def superuser_client(api_client, superuser):
    """Cliente autenticado como superusuario."""
    api_client.login(username='admin', password='AdminPass123!')
    return api_client


@pytest.fixture
def category():
    """Categoría de ejemplo."""
    from apps.catalog.models import Category
    return Category.objects.create(
        name='Tarjetas Gráficas',
        slug='tarjetas-graficas',
        description='GPUs para gaming de alto rendimiento',
        is_active=True,
        order=1,
    )


@pytest.fixture
def inactive_category():
    """Categoría inactiva de ejemplo."""
    from apps.catalog.models import Category
    return Category.objects.create(
        name='Procesadores',
        slug='procesadores',
        description='CPUs para gaming',
        is_active=False,
        order=2,
    )


@pytest.fixture
def brand():
    """Marca de ejemplo."""
    from apps.catalog.models import Brand
    return Brand.objects.create(
        name='NVIDIA',
        slug='nvidia',
        is_active=True,
    )


@pytest.fixture
def inactive_brand():
    """Marca inactiva de ejemplo."""
    from apps.catalog.models import Brand
    return Brand.objects.create(
        name='AMD',
        slug='amd',
        is_active=False,
    )


@pytest.fixture
def product(category, brand):
    """Producto activo de ejemplo."""
    from apps.catalog.models import Product
    return Product.objects.create(
        name='RTX 4090',
        slug='rtx-4090',
        description='Tarjeta gráfica de alta gama para gaming',
        price=Decimal('1999.99'),
        discount_price=Decimal('1799.99'),
        stock=10,
        warranty_months=36,
        brand=brand,
        category=category,
        is_active=True,
        is_featured=True,
    )


@pytest.fixture
def product_inactive(category, brand):
    """Producto inactivo de ejemplo."""
    from apps.catalog.models import Product
    return Product.objects.create(
        name='RTX 4080',
        slug='rtx-4080',
        description='Tarjeta gráfica de gama alta',
        price=Decimal('1199.99'),
        stock=5,
        warranty_months=24,
        brand=brand,
        category=category,
        is_active=False,
    )


@pytest.fixture
def product_out_of_stock(category, brand):
    """Producto sin stock."""
    from apps.catalog.models import Product
    return Product.objects.create(
        name='RTX 4070',
        slug='rtx-4070',
        description='Tarjeta gráfica sin stock',
        price=Decimal('799.99'),
        stock=0,
        warranty_months=24,
        brand=brand,
        category=category,
        is_active=True,
    )


@pytest.fixture
def product_spec(product):
    """Especificación de producto de ejemplo."""
    from apps.catalog.models import ProductSpec
    return ProductSpec.objects.create(
        product=product,
        name='VRAM',
        value='24 GB GDDR6X',
        order=1,
    )


@pytest.fixture
def order(regular_user):
    """Orden de ejemplo."""
    from apps.cart.models import Order
    return Order.objects.create(
        user=regular_user,
        client_name='Juan Pérez',
        client_email='user@example.com',
        client_phone='+57 300 123 4567',
        shipping_address='Calle 123 #45-67',
        shipping_city='Bogotá',
        shipping_postal_code='110111',
        shipping_country='Colombia',
        subtotal=Decimal('1999.99'),
        shipping_cost=Decimal('0.00'),
        tax=Decimal('0.00'),
        discount=Decimal('0.00'),
        total=Decimal('1999.99'),
        status='pendiente',
        payment_status='pendiente',
    )


@pytest.fixture
def order_paid(regular_user):
    """Orden pagada de ejemplo."""
    from apps.cart.models import Order
    return Order.objects.create(
        user=regular_user,
        client_name='María García',
        client_email='maria@example.com',
        shipping_address='Calle 456 #78-90',
        shipping_city='Medellín',
        shipping_postal_code='050001',
        shipping_country='Colombia',
        subtotal=Decimal('1799.99'),
        shipping_cost=Decimal('0.00'),
        tax=Decimal('0.00'),
        discount=Decimal('0.00'),
        total=Decimal('1799.99'),
        status='procesando',
        payment_status='pagado',
    )


@pytest.fixture
def order_item(order, product):
    """Item de orden de ejemplo."""
    from apps.cart.models import OrderItem
    return OrderItem.objects.create(
        order=order,
        product=product,
        product_name=product.name,
        product_sku=product.slug,
        brand_name=product.brand.name,
        quantity=2,
        unit_price=product.current_price,
        discount_price=product.discount_price,
    )


@pytest.fixture
def cart(regular_user):
    """Carrito de ejemplo."""
    from apps.cart.models import Cart
    return Cart.objects.create(user=regular_user)


@pytest.fixture
def cart_item(cart, product):
    """Item de carrito de ejemplo."""
    from apps.cart.models import CartItem
    return CartItem.objects.create(
        cart=cart,
        product=product,
        quantity=2,
    )


@pytest.fixture
def wishlist(regular_user):
    """Lista de deseos de ejemplo."""
    from apps.wishlist.models import Wishlist
    return Wishlist.objects.create(user=regular_user)


@pytest.fixture
def wishlist_item(wishlist, product):
    """Item de lista de deseos de ejemplo."""
    from apps.wishlist.models import WishlistItem
    return WishlistItem.objects.create(
        wishlist=wishlist,
        product=product,
        notify_price_drop=True,
        notify_back_in_stock=True,
    )
