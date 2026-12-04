"""
Asigna fotos reales locales a los productos.

Coloca tus imágenes en una de estas carpetas (con el nombre del slug del producto):
  - static/img/products/<slug>.jpg
  - static/img/products/<slug>.png
  - static/img/products/<slug>.webp
  - media/products/<slug>.jpg
  - media/products/<slug>.png
  - media/products/<slug>.webp

Ejemplo:
  static/img/products/nvidia-geforce-rtx-4090.jpg
  static/img/products/amd-ryzen-9-7950x.png

Uso:
    python manage.py assign_local_images [--dir static/img/products]
"""

import os
from django.core.management.base import BaseCommand
from django.conf import settings
from apps.catalog.models import Product, ProductImage


EXTENSIONS = ('.jpg', '.jpeg', '.png', '.webp')


def find_local_image(slug, search_dirs):
    """Busca un archivo local <slug>.<ext> en las carpetas dadas."""
    for search_dir in search_dirs:
        for ext in EXTENSIONS:
            candidate = os.path.join(search_dir, f'{slug}{ext}')
            if os.path.exists(candidate):
                return candidate
    return None


class Command(BaseCommand):
    help = "Asigna fotos reales locales a productos por nombre de archivo (slug)."

    def add_arguments(self, parser):
        parser.add_argument(
            '--dir',
            nargs='*',
            default=None,
            help="Carpetas adicionales donde buscar imágenes (ej: static/img/products)",
        )

    def handle(self, *args, **options):
        extra_dirs = options['dir'] or []

        # Carpetas por defecto donde buscar imágenes
        default_dirs = [
            os.path.join(settings.BASE_DIR, 'static', 'img', 'products'),
            os.path.join(settings.MEDIA_ROOT, 'products'),
        ]
        search_dirs = list(dict.fromkeys(default_dirs + extra_dirs))

        # Asegurar que exista la carpeta destino en media
        media_products_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        os.makedirs(media_products_dir, exist_ok=True)

        created = 0
        skipped = 0
        not_found = []

        for product in Product.objects.all().order_by('category__slug', 'name'):
            # Eliminar imágenes previas de este producto
            for img in product.images.all():
                if img.image and os.path.exists(img.image.path):
                    try:
                        os.remove(img.image.path)
                    except OSError:
                        pass
                img.delete()

            local_path = find_local_image(product.slug, search_dirs)

            if local_path is None:
                not_found.append(product.name)
                skipped += 1
                continue

            # Copiar archivo a media/products/<slug>.ext
            ext = os.path.splitext(local_path)[1].lower()
            filename = f'{product.slug}{ext}'
            dest_path = os.path.join(media_products_dir, filename)

            # Leer y escribir el archivo (evita problemas de cross-device)
            with open(local_path, 'rb') as src:
                data = src.read()
            with open(dest_path, 'wb') as dst:
                dst.write(data)

            relative_path = os.path.join('products', filename).replace(os.sep, '/')

            ProductImage.objects.create(
                product=product,
                image=relative_path,
                alt_text=f'Foto de {product.name}',
                order=0,
            )
            created += 1
            self.stdout.write(f"  + {product.name} <- {os.path.basename(local_path)}")

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS(f"Se asignaron {created} imágenes locales."))
        if skipped:
            self.stdout.write(
                self.style.WARNING(
                    f"{skipped} productos no tienen imagen local. "
                    "Coloca sus fotos en una de las carpetas buscadas y vuelve a ejecutar."
                )
            )
            if not_found:
                self.stdout.write("Productos sin imagen:")
                for name in not_found:
                    self.stdout.write(f"  - {name}")
