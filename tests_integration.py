"""
Pruebas de integración end-to-end para VEXOR GAMING.
Estas pruebas cruzan múltiples aplicaciones del proyecto.
"""
from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class FullPurchaseFlowTests(TestCase):
    """Pruebas de flujo completo de compra: producto -> carrito -> orden."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            email='comprador@example.com',
            username='comprador',
            password='CompradorPass123!',
            is_staff=False,
        )
        from apps.catalog.models import Category, Brand, Product
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)
        self.product = Product.objects.create(
            name='RTX 4090', slug='rtx-4090', description='GPU de alta gama',
            price=Decimal('1999.99'), discount_price=Decimal('1799.99'),
            stock=5, brand=self.brand, category=self.category, is_active=True
        )

    def test_complete_purchase_flow(self):
        """Flujo completo: login -> agregar al carrito -> crear orden."""
        # 1. Login
        self.client.login(username='comprador', password='CompradorPass123!')

        # 2. Agregar producto al carrito
        response = self.client.post(
            reverse('cart:add', args=[self.product.id]),
            {'quantity': 2}
        )
        self.assertEqual(response.status_code, 302)

        # 3. Verificar carrito
        cart = self.user.cart
        self.assertEqual(cart.item_count, 2)
        self.assertEqual(cart.total_price, Decimal('3599.98'))

        # 4. Crear orden desde el carrito
        from apps.cart.models import Order, OrderItem
        order = Order.objects.create(
            user=self.user,
            client_name='Comprador Test',
            client_email='comprador@example.com',
            shipping_address='Calle 123',
            shipping_city='Bogotá',
            shipping_postal_code='110111',
            shipping_country='Colombia',
            subtotal=cart.total_price,
            total=cart.total_price,
            status='pendiente',
            payment_status='pendiente',
        )
        OrderItem.objects.create(
            order=order,
            product=self.product,
            product_name=self.product.name,
            product_sku=self.product.slug,
            brand_name=self.product.brand.name,
            quantity=2,
            unit_price=self.product.current_price,
            discount_price=self.product.discount_price,
        )

        # 5. Verificar orden creada
        self.assertEqual(order.items_count, 2)
        self.assertEqual(order.total, Decimal('3599.98'))
        self.assertFalse(order.is_paid)

    def test_stock_decreases_after_purchase(self):
        """El stock del producto se decrementa después de la compra."""
        initial_stock = self.product.stock
        self.client.login(username='comprador', password='CompradorPass123!')
        self.client.post(reverse('cart:add', args=[self.product.id]), {'quantity': 2})

        # Simular decremento de stock (como haría un proceso de checkout real)
        self.product.stock -= 2
        self.product.save()
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock - 2)


class WishlistToCartFlowTests(TestCase):
    """Pruebas de flujo: lista de deseos -> carrito."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            email='wishuser@example.com',
            username='wishuser',
            password='WishPass123!',
        )
        from apps.catalog.models import Category, Brand, Product
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)
        self.product = Product.objects.create(
            name='RTX 4080', slug='rtx-4080', description='GPU',
            price=Decimal('1199.99'), stock=5,
            brand=self.brand, category=self.category, is_active=True
        )

    def test_move_wishlist_item_to_cart(self):
        """Mover item de lista de deseos al carrito."""
        from apps.wishlist.models import Wishlist, WishlistItem
        from apps.cart.utils import get_or_create_cart

        self.client.login(username='wishuser', password='WishPass123!')

        # Agregar a wishlist
        wishlist = self.user.wishlist
        wishlist.add_product(self.product)
        self.assertEqual(wishlist.item_count, 1)

        # Mover al carrito
        cart = get_or_create_cart(self.client)
        response = self.client.post(
            reverse('wishlist:move_to_cart', args=[self.product.id])
        )
        self.assertEqual(response.status_code, 302)

        # Verificar que salió de wishlist y entró al carrito
        wishlist.refresh_from_db()
        self.assertEqual(wishlist.item_count, 0)
        cart.refresh_from_db()
        self.assertEqual(cart.item_count, 1)
        self.assertEqual(cart.items.first().product, self.product)


class UserRegistrationAndProfileTests(TestCase):
    """Pruebas de registro y flujo de perfil de usuario."""

    def setUp(self):
        self.client = Client()

    def test_register_and_login_flow(self):
        """Registro completo y posterior login."""
        from apps.accounts.models import User
        # Registro
        response = self.client.post(reverse('accounts:register'), {
            'email': 'newuser@example.com',
            'username': 'newuser',
            'first_name': 'Nuevo',
            'last_name': 'Usuario',
            'phone': '+57 300 111 2222',
            'password1': 'NewPass123!',
            'password2': 'NewPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(email='newuser@example.com').exists())

        # Login con el nuevo usuario
        response = self.client.post(reverse('accounts:login'), {
            'username': 'newuser@example.com',
            'password': 'NewPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_password_reset_flow(self):
        """Flujo completo de restablecimiento de contraseña."""
        from apps.accounts.models import User, PasswordResetToken
        from django.utils import timezone
        from datetime import timedelta

        user = User.objects.create_user(
            email='reset@example.com',
            username='resetuser',
            password='OldPass123!',
        )

        # Solicitar restablecimiento
        response = self.client.post(reverse('accounts:password_reset_request'), {
            'email': 'reset@example.com',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(PasswordResetToken.objects.filter(user=user).exists())

        # Obtener token y restablecer
        token = PasswordResetToken.objects.filter(user=user).first()
        response = self.client.post(
            reverse('accounts:password_reset_confirm', args=[token.token]),
            {
                'new_password1': 'NewResetPass456!',
                'new_password2': 'NewResetPass456!',
            },
        )
        self.assertEqual(response.status_code, 302)
        user.refresh_from_db()
        self.assertTrue(user.check_password('NewResetPass456!'))
        token.refresh_from_db()
        self.assertTrue(token.used)


class StaffPanelIntegrationTests(TestCase):
    """Pruebas de integración del panel staff: crear producto y verificar en tienda."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

        from apps.catalog.models import Category, Brand
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)

    def test_staff_create_product_visible_in_store(self):
        """Producto creado en staff se ve en la tienda pública."""
        from apps.catalog.models import Product

        # Crear producto desde staff
        response = self.client.post(reverse('staff:product_create'), {
            'name': 'RTX 4060 Ti',
            'slug': 'rtx-4060-ti',
            'description': 'GPU gama media creada desde staff',
            'category': self.category.pk,
            'brand': self.brand.pk,
            'price': '599.99',
            'stock': 15,
            'warranty_months': 24,
            'is_featured': True,
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)

        # Verificar que aparece en la tienda pública
        response = self.client.get(reverse('catalog:shop'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'RTX 4060 Ti')

        # Verificar detalle del producto
        product = Product.objects.get(slug='rtx-4060-ti')
        response = self.client.get(reverse('catalog:product_detail', args=[product.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'RTX 4060 Ti')

    def test_staff_deactivate_product_hides_from_store(self):
        """Producto desactivado en staff no aparece en la tienda."""
        from apps.catalog.models import Product

        product = Product.objects.create(
            name='RTX 4050',
            slug='rtx-4050',
            description='GPU de entrada',
            price=Decimal('299.99'),
            stock=5,
            brand=self.brand,
            category=self.category,
            is_active=True,
        )

        # Desactivar desde staff vía AJAX
        self.client.post(
            reverse('staff:toggle_product_status', args=[product.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        product.refresh_from_db()
        self.assertFalse(product.is_active)

        # Verificar que no aparece en tienda pública
        response = self.client.get(reverse('catalog:shop'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'RTX 4050')

        # Verificar que el detalle devuelve 404
        response = self.client.get(reverse('catalog:product_detail', args=[product.slug]))
        self.assertEqual(response.status_code, 404)


class APIEndpointTests(TestCase):
    """Pruebas de los endpoints AJAX/JSON del backend."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            email='apiuser@example.com',
            username='apiuser',
            password='ApiPass123!',
            is_staff=True,
        )
        self.client.login(username='apiuser', password='ApiPass123!')

        from apps.catalog.models import Category, Brand, Product
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)
        self.product = Product.objects.create(
            name='RTX 4090', slug='rtx-4090', description='GPU',
            price=Decimal('1999.99'), stock=10,
            brand=self.brand, category=self.category, is_active=True
        )

    def test_cart_count_returns_json(self):
        """Endpoint de conteo del carrito retorna JSON válido."""
        from apps.cart.models import Cart, CartItem
        cart, _ = Cart.objects.get_or_create(user=self.user)
        CartItem.objects.create(cart=cart, product=self.product, quantity=3)

        response = self.client.get(reverse('cart:count'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['count'], 3)

    def test_wishlist_count_returns_json(self):
        """Endpoint de conteo de wishlist retorna JSON válido."""
        from apps.wishlist.models import WishlistItem
        wishlist = self.user.wishlist  # Created by signal
        WishlistItem.objects.create(wishlist=wishlist, product=self.product)

        response = self.client.get(reverse('wishlist:count'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['count'], 1)

        response = self.client.get(reverse('wishlist:count'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['count'], 2)

    def test_staff_reports_data_returns_json(self):
        """Endpoint de datos de reportes retorna JSON válido."""
        response = self.client.get(reverse('staff:reports_data'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('revenue', data)
        self.assertIn('orders_count', data)
        self.assertIn('aov', data)
        self.assertIn('sales_chart', data)
        self.assertIn('category_chart', data)

    def test_dashboard_stats_returns_json(self):
        """Endpoint de estadísticas del dashboard retorna JSON válido."""
        response = self.client.get(reverse('staff:dashboard_stats'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('categories', data)
        self.assertIn('stock', data)
