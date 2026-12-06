"""
Tests for VEXOR GAMING Staff panel app.
"""
from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class StaffAuthTests(TestCase):
    """Pruebas de autenticación y permisos del panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.regular_user = User.objects.create_user(
            email='user@example.com',
            username='regular_user',
            password='UserPass123!',
            is_staff=False,
        )

    def test_login_redirects_authenticated_staff(self):
        """Un usuario staff autenticado no puede acceder al login."""
        self.client.login(username='staff_user', password='StaffPass123!')
        response = self.client.get(reverse('staff:login'))
        self.assertEqual(response.status_code, 302)

    def test_staff_required_mixin_blocks_regular_user(self):
        """Usuario sin is_staff recibe 403 en vistas de staff."""
        self.client.login(username='regular_user', password='UserPass123!')
        response = self.client.get(reverse('staff:dashboard'))
        self.assertEqual(response.status_code, 403)

    def test_staff_required_mixin_blocks_anonymous(self):
        """Usuario anónimo es redirigido al login de staff."""
        response = self.client.get(reverse('staff:dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('staff:login', response.url)

    def test_staff_dashboard_access(self):
        """Usuario staff puede acceder al dashboard."""
        self.client.login(username='staff_user', password='StaffPass123!')
        response = self.client.get(reverse('staff:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/dashboard.html')


class StaffCategoryTests(TestCase):
    """Pruebas de gestión de categorías desde el panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

    def test_category_list_view(self):
        """Lista de categorías se renderiza correctamente."""
        response = self.client.get(reverse('staff:category_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/catalog/category_list.html')

    def test_category_create(self):
        """Crear categoría desde el panel staff."""
        response = self.client.post(reverse('staff:category_create'), {
            'name': 'Procesadores',
            'slug': 'procesadores',
            'description': 'CPUs para gaming',
            'icon': 'cpu',
            'is_active': True,
            'order': 1,
        })
        self.assertEqual(response.status_code, 302)
        from apps.catalog.models import Category
        self.assertTrue(Category.objects.filter(slug='procesadores').exists())

    def test_category_edit(self):
        """Editar categoría desde el panel staff."""
        from apps.catalog.models import Category
        cat = Category.objects.create(
            name='Memoria RAM',
            slug='memoria-ram',
            description='Memoria RAM',
            is_active=True,
        )
        response = self.client.post(reverse('staff:category_edit', args=[cat.pk]), {
            'name': 'Memoria RAM DDR5',
            'slug': 'memoria-ram-ddr5',
            'description': 'Memoria RAM DDR5',
            'icon': 'ram',
            'is_active': True,
            'order': 2,
        })
        self.assertEqual(response.status_code, 302)
        cat.refresh_from_db()
        self.assertEqual(cat.name, 'Memoria RAM DDR5')

    def test_category_delete(self):
        """Eliminar categoría desde el panel staff."""
        from apps.catalog.models import Category
        cat = Category.objects.create(
            name='Almacenamiento',
            slug='almacenamiento',
            description='SSD y HDD',
            is_active=True,
        )
        response = self.client.post(reverse('staff:category_delete', args=[cat.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Category.objects.filter(pk=cat.pk).exists())


class StaffBrandTests(TestCase):
    """Pruebas de gestión de marcas desde el panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

    def test_brand_list_view(self):
        """Lista de marcas se renderiza correctamente."""
        response = self.client.get(reverse('staff:brand_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/catalog/brand_list.html')

    def test_brand_create(self):
        """Crear marca desde el panel staff."""
        response = self.client.post(reverse('staff:brand_create'), {
            'name': 'AMD',
            'slug': 'amd',
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)
        from apps.catalog.models import Brand
        self.assertTrue(Brand.objects.filter(slug='amd').exists())

    def test_brand_edit(self):
        """Editar marca desde el panel staff."""
        from apps.catalog.models import Brand
        brand = Brand.objects.create(
            name='Intel',
            slug='intel',
            is_active=True,
        )
        response = self.client.post(reverse('staff:brand_edit', args=[brand.pk]), {
            'name': 'Intel Core',
            'slug': 'intel-core',
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)
        brand.refresh_from_db()
        self.assertEqual(brand.name, 'Intel Core')

    def test_brand_delete(self):
        """Eliminar marca desde el panel staff."""
        from apps.catalog.models import Brand
        brand = Brand.objects.create(
            name='Corsair',
            slug='corsair',
            is_active=True,
        )
        response = self.client.post(reverse('staff:brand_delete', args=[brand.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Brand.objects.filter(pk=brand.pk).exists())


class StaffProductTests(TestCase):
    """Pruebas de gestión de productos desde el panel staff."""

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
        self.category = Category.objects.create(
            name='Tarjetas Gráficas',
            slug='tarjetas-graficas',
            is_active=True,
        )
        self.brand = Brand.objects.create(
            name='NVIDIA',
            slug='nvidia',
            is_active=True,
        )

    def test_product_list_view(self):
        """Lista de productos se renderiza correctamente."""
        response = self.client.get(reverse('staff:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/catalog/product_list.html')

    def test_product_create(self):
        """Crear producto desde el panel staff."""
        response = self.client.post(reverse('staff:product_create'), {
            'name': 'RTX 4090',
            'slug': 'rtx-4090',
            'description': 'Mejor GPU del mercado',
            'category': self.category.pk,
            'brand': self.brand.pk,
            'price': '1999.99',
            'stock': 10,
            'warranty_months': 36,
            'is_featured': True,
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)
        from apps.catalog.models import Product
        self.assertTrue(Product.objects.filter(slug='rtx-4090').exists())

    def test_product_edit(self):
        """Editar producto desde el panel staff."""
        from apps.catalog.models import Product
        product = Product.objects.create(
            name='RTX 4080',
            slug='rtx-4080',
            description='GPU gama alta',
            price=Decimal('1199.99'),
            stock=5,
            brand=self.brand,
            category=self.category,
            is_active=True,
        )
        response = self.client.post(reverse('staff:product_edit', args=[product.pk]), {
            'name': 'RTX 4080 Super',
            'slug': 'rtx-4080-super',
            'description': 'GPU gama alta actualizada',
            'category': self.category.pk,
            'brand': self.brand.pk,
            'price': '1299.99',
            'stock': 8,
            'warranty_months': 36,
            'is_featured': False,
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)
        product.refresh_from_db()
        self.assertEqual(product.name, 'RTX 4080 Super')
        self.assertEqual(product.price, Decimal('1299.99'))

    def test_product_delete(self):
        """Eliminar producto desde el panel staff."""
        from apps.catalog.models import Product
        product = Product.objects.create(
            name='RTX 4070',
            slug='rtx-4070',
            description='GPU gama media',
            price=Decimal('799.99'),
            stock=5,
            brand=self.brand,
            category=self.category,
            is_active=True,
        )
        response = self.client.post(reverse('staff:product_delete', args=[product.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Product.objects.filter(pk=product.pk).exists())

    def test_product_detail_view(self):
        """Vista de detalle de producto en staff."""
        from apps.catalog.models import Product
        product = Product.objects.create(
            name='RTX 4060',
            slug='rtx-4060',
            description='GPU gama media',
            price=Decimal('599.99'),
            stock=5,
            brand=self.brand,
            category=self.category,
            is_active=True,
        )
        response = self.client.get(reverse('staff:product_detail', args=[product.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/catalog/product_detail.html')
        self.assertEqual(response.context['product'], product)


class StaffOrderTests(TestCase):
    """Pruebas de gestión de órdenes desde el panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

        from apps.accounts.models import User
        self.user = User.objects.create_user(
            email='cliente@example.com',
            username='cliente',
            password='ClientPass123!',
        )
        from apps.catalog.models import Category, Brand, Product
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)
        self.product = Product.objects.create(
            name='RTX 4090', slug='rtx-4090', description='GPU',
            price=Decimal('1999.99'), stock=10,
            brand=self.brand, category=self.category, is_active=True
        )
        from apps.cart.models import Order
        self.order = Order.objects.create(
            user=self.user,
            client_name='Cliente Test',
            client_email='cliente@example.com',
            shipping_address='Calle 123',
            shipping_city='Bogotá',
            shipping_postal_code='110111',
            shipping_country='Colombia',
            subtotal=Decimal('1999.99'),
            total=Decimal('1999.99'),
            status='pendiente',
            payment_status='pendiente',
        )

    def test_order_list_view(self):
        """Lista de órdenes se renderiza correctamente."""
        response = self.client.get(reverse('staff:order_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/orders/order_list.html')

    def test_order_detail_view(self):
        """Vista de detalle de orden en staff."""
        response = self.client.get(reverse('staff:order_detail', args=[self.order.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/orders/order_detail.html')
        self.assertEqual(response.context['order'], self.order)

    def test_order_update_status_ajax(self):
        """Actualizar estado de orden vía AJAX."""
        response = self.client.post(
            reverse('staff:order_update_status', args=[self.order.pk]),
            {'status': 'procesando'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'procesando')

    def test_order_update_status_invalid(self):
        """Estado inválido no se acepta."""
        response = self.client.post(
            reverse('staff:order_update_status', args=[self.order.pk]),
            {'status': 'estado_invalido'},
        )
        self.assertEqual(response.status_code, 302)  # Redirect con mensaje de error
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'pendiente')


class StaffUserManagementTests(TestCase):
    """Pruebas de gestión de usuarios desde el panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

        self.regular_user = User.objects.create_user(
            email='regular@example.com',
            username='regular_user',
            password='UserPass123!',
            is_staff=False,
            is_active=True,
        )

    def test_user_list_view(self):
        """Lista de usuarios se renderiza correctamente."""
        response = self.client.get(reverse('staff:user_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/users/user_list.html')

    def test_user_detail_view(self):
        """Vista de detalle de usuario en staff."""
        response = self.client.get(reverse('staff:user_detail', args=[self.regular_user.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'staff/users/user_detail.html')
        self.assertEqual(response.context['object'], self.regular_user)

    def test_toggle_user_active_ajax(self):
        """Activar/desactivar usuario vía AJAX."""
        response = self.client.post(
            reverse('staff:toggle_user_active', args=[self.regular_user.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        self.regular_user.refresh_from_db()
        self.assertFalse(self.regular_user.is_active)

    def test_toggle_user_staff_ajax(self):
        """Asignar/quitar permisos de staff vía AJAX."""
        response = self.client.post(
            reverse('staff:toggle_user_staff', args=[self.regular_user.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        self.regular_user.refresh_from_db()
        self.assertTrue(self.regular_user.is_staff)


class StaffAjaxTests(TestCase):
    """Pruebas de endpoints AJAX del panel staff."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            email='staff@example.com',
            username='staff_user',
            password='StaffPass123!',
            is_staff=True,
        )
        self.client.login(username='staff_user', password='StaffPass123!')

        from apps.catalog.models import Category, Brand, Product
        self.category = Category.objects.create(name='GPU', slug='gpu', is_active=True)
        self.brand = Brand.objects.create(name='NVIDIA', slug='nvidia', is_active=True)
        self.product = Product.objects.create(
            name='RTX 4090', slug='rtx-4090', description='GPU',
            price=Decimal('1999.99'), stock=10,
            brand=self.brand, category=self.category, is_active=True
        )

    def test_generate_slug_ajax(self):
        """Generar slug vía AJAX."""
        response = self.client.get(
            reverse('staff:generate_slug'),
            {'name': 'Nuevo Producto Test', 'model': 'product'},
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('slug', data)
        self.assertEqual(data['slug'], 'nuevo-producto-test')

    def test_toggle_product_status_ajax(self):
        """Activar/desactivar producto vía AJAX."""
        response = self.client.post(
            reverse('staff:toggle_product_status', args=[self.product.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.product.refresh_from_db()
        self.assertFalse(self.product.is_active)

    def test_toggle_product_featured_ajax(self):
        """Destacar/quitar destacado de producto vía AJAX."""
        response = self.client.post(
            reverse('staff:toggle_product_featured', args=[self.product.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])

    def test_bulk_action_products_ajax(self):
        """Acción en lote sobre productos."""
        response = self.client.post(
            reverse('staff:bulk_action_products'),
            {'action': 'activate', 'ids': [self.product.pk]},
        )
        self.assertEqual(response.status_code, 302)

    def test_reports_data_ajax(self):
        """Datos de reportes vía AJAX."""
        response = self.client.get(reverse('staff:reports_data'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('revenue', data)
        self.assertIn('orders_count', data)

    def test_dashboard_stats_ajax(self):
        """Estadísticas del dashboard vía AJAX."""
        response = self.client.get(reverse('staff:dashboard_stats'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('categories', data)
        self.assertIn('stock', data)
