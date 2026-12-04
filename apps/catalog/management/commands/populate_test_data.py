"""Comando para poblar la base de datos con productos de prueba."""

from django.core.management.base import BaseCommand
from django.db import transaction
from apps.catalog.models import Category, Brand, Product


class Command(BaseCommand):
    help = "Crea categorías, marcas y productos de prueba en la base de datos."

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write("Creando categorías...")
            categorias = self.crear_categorias()

            self.stdout.write("Creando marcas...")
            marcas = self.crear_marcas()

            self.stdout.write("Creando productos...")
            self.crear_productos(categorias, marcas)

        self.stdout.write(self.style.SUCCESS("¡Datos de prueba creados correctamente!"))

    def crear_categorias(self):
        datos = [
            {
                "name": "Tarjetas Gráficas",
                "slug": "tarjetas-graficas",
                "description": "GPUs para gaming y renderizado",
                "icon": "gpu",
                "order": 1,
            },
            {
                "name": "Procesadores",
                "slug": "procesadores",
                "description": "CPUs para todo tipo de uso",
                "icon": "cpu",
                "order": 2,
            },
            {
                "name": "Memoria RAM",
                "slug": "memoria-ram",
                "description": "Módulos DDR4 y DDR5",
                "icon": "ram",
                "order": 3,
            },
            {
                "name": "Placas Madre",
                "slug": "placas-madres",
                "description": "Motherboards para Intel y AMD",
                "icon": "motherboard",
                "order": 4,
            },
            {
                "name": "Almacenamiento SSD",
                "slug": "almacenamiento-ssd",
                "description": "Discos de estado sólido NVMe y SATA",
                "icon": "ssd",
                "order": 5,
            },
            {
                "name": "Fuentes de Poder",
                "slug": "fuentes-poder",
                "description": "PSUs con certificación 80 Plus",
                "icon": "psu",
                "order": 6,
            },
            {
                "name": "Gabinetes",
                "slug": "gabinetes",
                "description": "Cases para PC gaming",
                "icon": "case",
                "order": 7,
            },
            {
                "name": "Monitores",
                "slug": "monitores",
                "description": "Pantallas para gaming y oficina",
                "icon": "monitor",
                "order": 8,
            },
            {
                "name": "Teclados",
                "slug": "teclados",
                "description": "Teclados mecánicos y de membrana",
                "icon": "keyboard",
                "order": 9,
            },
            {
                "name": "Mouses",
                "slug": "mouses",
                "description": "Ratones gaming y ergonómicos",
                "icon": "mouse",
                "order": 10,
            },
        ]

        categorias = {}
        for d in datos:
            cat, created = Category.objects.get_or_create(
                slug=d["slug"], defaults=d
            )
            categorias[d["slug"]] = cat
            if created:
                self.stdout.write(f"  + Categoría: {cat.name}")
        return categorias

    def crear_marcas(self):
        datos = [
            {"name": "NVIDIA", "slug": "nvidia", "is_active": True},
            {"name": "AMD", "slug": "amd", "is_active": True},
            {"name": "Intel", "slug": "intel", "is_active": True},
            {"name": "Corsair", "slug": "corsair", "is_active": True},
            {"name": "Kingston", "slug": "kingston", "is_active": True},
            {"name": "Samsung", "slug": "samsung", "is_active": True},
            {"name": "ASUS", "slug": "asus", "is_active": True},
            {"name": "MSI", "slug": "msi", "is_active": True},
            {"name": "Gigabyte", "slug": "gigabyte", "is_active": True},
            {"name": "Cooler Master", "slug": "cooler-master", "is_active": True},
        ]

        marcas = {}
        for d in datos:
            mar, created = Brand.objects.get_or_create(slug=d["slug"], defaults=d)
            marcas[d["slug"]] = mar
            if created:
                self.stdout.write(f"  + Marca: {mar.name}")
        return marcas

    def crear_productos(self, categorias, marcas):
        productos = [
            # Tarjetas gráficas
            {
                "name": "NVIDIA GeForce RTX 4090 24GB GDDR6X",
                "slug": "nvidia-geforce-rtx-4090-24gb",
                "description": "La tarjeta gráfica más potente del mercado para gaming 4K y trabajo profesional.",
                "price": 7499900,
                "stock": 5,
                "warranty_months": 24,
                "brand": marcas["nvidia"],
                "categoria": categorias["tarjetas-graficas"],
                "is_featured": True,
                "units_sold": 12,
            },
            {
                "name": "NVIDIA GeForce RTX 4070 Super 12GB GDDR6X",
                "slug": "nvidia-geforce-rtx-4070-super-12gb",
                "description": "Excelente rendimiento en 1440p con tecnología DLSS 3.",
                "price": 2899900,
                "discount_price": 2699900,
                "stock": 12,
                "warranty_months": 24,
                "brand": marcas["nvidia"],
                "categoria": categorias["tarjetas-graficas"],
                "is_featured": True,
                "units_sold": 24,
            },
            {
                "name": "AMD Radeon RX 7900 XTX 24GB GDDR6",
                "slug": "amd-radeon-rx-7900-xtx-24gb",
                "description": "Buque insignia de AMD para gaming en 4K con alto rendimiento.",
                "price": 4599900,
                "stock": 8,
                "warranty_months": 24,
                "brand": marcas["amd"],
                "categoria": categorias["tarjetas-graficas"],
                "is_featured": False,
                "units_sold": 8,
            },
            # Procesadores
            {
                "name": "Intel Core i9-14900K 24 núcleos",
                "slug": "intel-core-i9-14900k",
                "description": "Procesador de gama alta para gaming y creación de contenido.",
                "price": 2999900,
                "stock": 15,
                "warranty_months": 36,
                "brand": marcas["intel"],
                "categoria": categorias["procesadores"],
                "is_featured": True,
                "units_sold": 18,
            },
            {
                "name": "AMD Ryzen 9 7950X 16 núcleos",
                "slug": "amd-ryzen-9-7950x",
                "description": "Procesador AM5 con excelente rendimiento multinúcleo.",
                "price": 2799900,
                "discount_price": 2599900,
                "stock": 10,
                "warranty_months": 36,
                "brand": marcas["amd"],
                "categoria": categorias["procesadores"],
                "is_featured": True,
                "units_sold": 14,
            },
            {
                "name": "Intel Core i5-13600K 14 núcleos",
                "slug": "intel-core-i5-13600k",
                "description": "Excelente relación calidad-precio para gaming.",
                "price": 1499900,
                "stock": 20,
                "warranty_months": 36,
                "brand": marcas["intel"],
                "categoria": categorias["procesadores"],
                "is_featured": False,
                "units_sold": 32,
            },
            # Memoria RAM
            {
                "name": "Corsair Vengeance DDR5 32GB (2x16GB) 6000MHz",
                "slug": "corsair-vengeance-ddr5-32gb-6000mhz",
                "description": "Memoria DDR5 de alta velocidad para sistemas modernos.",
                "price": 899900,
                "stock": 25,
                "warranty_months": 60,
                "brand": marcas["corsair"],
                "categoria": categorias["memoria-ram"],
                "is_featured": True,
                "units_sold": 40,
            },
            {
                "name": "Kingston Fury Beast DDR4 16GB (2x8GB) 3200MHz",
                "slug": "kingston-fury-beast-ddr4-16gb-3200mhz",
                "description": "Memoria DDR4 confiable para gaming y oficina.",
                "price": 399900,
                "discount_price": 349900,
                "stock": 30,
                "warranty_months": 60,
                "brand": marcas["kingston"],
                "categoria": categorias["memoria-ram"],
                "is_featured": False,
                "units_sold": 55,
            },
            # Almacenamiento
            {
                "name": "Samsung 990 Pro 2TB NVMe M.2 SSD",
                "slug": "samsung-990-pro-2tb-nvme",
                "description": "Disco SSD NVMe de alta velocidad para cargas rápidas.",
                "price": 1199900,
                "stock": 18,
                "warranty_months": 60,
                "brand": marcas["samsung"],
                "categoria": categorias["almacenamiento-ssd"],
                "is_featured": False,
                "units_sold": 22,
            },
            # Placas madre
            {
                "name": "ASUS ROG Strix Z790-E Gaming WiFi",
                "slug": "asus-rog-strix-z790-e-gaming-wifi",
                "description": "Placa madre para Intel LGA1700 con WiFi 6E.",
                "price": 1899900,
                "stock": 10,
                "warranty_months": 36,
                "brand": marcas["asus"],
                "categoria": categorias["placas-madres"],
                "is_featured": False,
                "units_sold": 9,
            },
            # Fuentes de poder
            {
                "name": "Cooler Master MWE 750W 80 Plus Bronze",
                "slug": "cooler-master-mwe-750w-bronce",
                "description": "Fuente de poder confiable para sistemas de gama media.",
                "price": 499900,
                "stock": 15,
                "warranty_months": 60,
                "brand": marcas["cooler-master"],
                "categoria": categorias["fuentes-poder"],
                "is_featured": False,
                "units_sold": 28,
            },
            # Gabinetes
            {
                "name": "MSI MAG Forge 112R Gabinete Gaming",
                "slug": "msi-mag-forge-112r",
                "description": "Gabinete con panel lateral de vidrio y ventiladores incluidos.",
                "price": 599900,
                "discount_price": 549900,
                "stock": 12,
                "warranty_months": 24,
                "brand": marcas["msi"],
                "categoria": categorias["gabinetes"],
                "is_featured": False,
                "units_sold": 16,
            },
            # Monitores
            {
                "name": "Gigabyte M27Q 27\" 1440p 170Hz",
                "slug": "gigabyte-m27q-27-1440p-170hz",
                "description": "Monitor IPS 27 pulgadas con tasa de refresco de 170Hz.",
                "price": 1299900,
                "stock": 8,
                "warranty_months": 36,
                "brand": marcas["gigabyte"],
                "categoria": categorias["monitores"],
                "is_featured": False,
                "units_sold": 11,
            },
        ]

        for p in productos:
            prod, created = Product.objects.get_or_create(
                slug=p["slug"],
                defaults={
                    "name": p["name"],
                    "description": p["description"],
                    "price": p["price"],
                    "discount_price": p.get("discount_price"),
                    "stock": p["stock"],
                    "warranty_months": p["warranty_months"],
                    "brand": p["brand"],
                    "category": p["categoria"],
                    "is_featured": p["is_featured"],
                    "units_sold": p["units_sold"],
                    "is_active": True,
                },
            )
            if created:
                self.stdout.write(f"  + Producto: {prod.name}")
