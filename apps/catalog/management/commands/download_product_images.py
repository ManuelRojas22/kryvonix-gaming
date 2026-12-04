"""
Descarga fotos reales (aleatorias) de picsum.photos y las asigna a los productos.
Cada categoría recibe una semilla diferente para que sus productos tengan
imágenes visualmente relacionadas entre sí (p. ej. tarjetas gráficas se ven
similares, procesadores similares, etc.).

Uso:
    python manage.py download_product_images

Requiere conexión a Internet.
"""

import os
import shutil
import urllib.request
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.files.base import ContentFile
from apps.catalog.models import Product, ProductImage


# Un número distinto por categoría => estilo visual similar dentro de cada grupo
# picsum.photos usa ?random=<numero> para imágenes reproducibles
CATEGORY_SEEDS = {
    'tarjetas-graficas': 1,
    'procesadores': 2,
    'memoria-ram': 3,
    'placas-madres': 4,
    'almacenamiento-ssd': 5,
    'fuentes-poder': 6,
    'gabinetes': 7,
    'monitores': 8,
    'teclados': 9,
    'mouses': 10,
}

IMAGE_SIZE = '600x600'


def download_image(url, timeout=20):
    """Descarga una URL y devuelve su contenido en bytes o None si falla."""
    try:
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0 (VexorGaming Image Downloader)'},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except Exception as exc:
        print(f"      [!] Error descargando {url}: {exc}")
        return None


class Command(BaseCommand):
    help = "Descarga fotos reales aleatorias y las asigna a los productos sin imagen."

    def handle(self, *args, **options):
        media_products_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        os.makedirs(media_products_dir, exist_ok=True)

        # Limpiar imágenes previas (SVG placeholders y fotos viejas)
        products_with_images = Product.objects.filter(images__isnull=False).distinct()
        for product in products_with_images:
            for img in product.images.all():
                # Borrar archivo físico si existe
                if img.image and os.path.exists(img.image.path):
                    try:
                        os.remove(img.image.path)
                    except OSError:
                        pass
                img.delete()
        self.stdout.write("Imágenes previas eliminadas.")

        created = 0
        failed = 0

        for product in Product.objects.all().order_by('category__slug', 'name'):
            category_slug = product.category.slug
            seed_num = CATEGORY_SEEDS.get(category_slug, 99)
            image_url = f"https://picsum.photos/{IMAGE_SIZE}?random={seed_num}"

            self.stdout.write(f"Descargando imagen para: {product.name} ...", ending=' ')
            data = download_image(image_url)

            if data is None:
                self.stdout.write(self.style.WARNING("FALLÓ"))
                failed += 1
                continue

            filename = f"{product.slug}.jpg"
            filepath = os.path.join(media_products_dir, filename)

            with open(filepath, 'wb') as f:
                f.write(data)

            relative_path = os.path.join('products', filename).replace(os.sep, '/')

            ProductImage.objects.create(
                product=product,
                image=relative_path,
                alt_text=f'Foto de {product.name}',
                order=0,
            )
            created += 1
            self.stdout.write(self.style.SUCCESS("OK"))

        self.stdout.write(
            self.style.SUCCESS(
                f"\nSe descargaron {created} imágenes reales en {media_products_dir}"
            )
        )
        if failed:
            self.stdout.write(self.style.WARNING(f"{failed} productos fallaron (verifica conexión a Internet)."))
