"""
Asigna imágenes placeholder (SVG generado) a todos los productos que no tienen imágenes.
Genera un archivo SVG por producto con su nombre y categoría, guardado en media/products/.
"""

import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.files.base import ContentFile
from apps.catalog.models import Product, ProductImage


def svg_placeholder(text, width=600, height=600):
    """Genera un SVG placeholder con el texto dado."""
    escaped = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="#0f172a" rx="16" ry="16"/>
  <circle cx="{width/2}" cy="{height/2 - 40}" r="70" fill="#1e293b"/>
  <rect x="{width/2 - 25}" cy="{height/2 + 60}" width="50" height="4" fill="#38bdf8" rx="2"/>
  <text x="{width/2}" y="{height/2 + 140}" font-family="Inter, sans-serif" font-size="20" fill="#94a3b8" text-anchor="middle">{escaped}</text>
  <text x="{width/2}" y="{height/2 + 170}" font-family="Inter, sans-serif" font-size="14" fill="#64748b" text-anchor="middle">Sin imagen</text>
</svg>'''


class Command(BaseCommand):
    help = "Asigna imágenes placeholder SVG a productos sin imagen."

    def handle(self, *args, **options):
        media_products_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        os.makedirs(media_products_dir, exist_ok=True)

        products_without_image = Product.objects.filter(images__isnull=True).distinct()
        created = 0

        for product in products_without_image:
            svg_content = svg_placeholder(product.name)
            filename = f"{product.slug}.svg"
            filepath = os.path.join(media_products_dir, filename)

            # Guardar archivo SVG en disco
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(svg_content)

            # Crear registro ProductImage asociando el archivo
            # Django ImageField guarda la ruta relativa a MEDIA_ROOT
            relative_path = os.path.join('products', filename).replace(os.sep, '/')

            ProductImage.objects.create(
                product=product,
                image=relative_path,
                alt_text=f'Imagen de {product.name}',
                order=0,
            )
            created += 1
            self.stdout.write(f"  + Imagen creada para: {product.name}")

        self.stdout.write(self.style.SUCCESS(f"\nSe crearon {created} imágenes placeholder en {media_products_dir}"))
        self.stdout.write("Nota: Para servir archivos media en desarrollo, asegúrate de tener la URL de media configurada en urls.py")
