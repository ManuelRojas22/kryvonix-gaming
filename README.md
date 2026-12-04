# VEXOR GAMING

[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)](https://www.python.org/downloads/)
[![Django](https://img.shields.io/badge/Django-5.2-green.svg)](https://www.djangoproject.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.x-38B2AC.svg)](https://tailwindcss.com/)
[![Alpine.js](https://img.shields.io/badge/Alpine.js-3.x-8BC0D0.svg)](https://alpinejs.dev/)
[![GSAP](https://img.shields.io/badge/GSAP-3.x-88CE02.svg)](https://greensock.com/gsap/)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎮 Características / Features

| Categoría / Category | Detalles / Details |
|---|---|
| **Catálogo / Catalog** | Productos, categorías, marcas, especificaciones técnicas |
| **Tienda / Store** | Filtros: búsqueda textual, categoría, marca, rango de precio, disponibilidad |
| **Ordenamiento / Sorting** | Precio ↑/↓, más vendidos, más recientes, mayor descuento |
| **UX** | Paginación con preservación de filtros en URL, galería de imágenes, productos relacionados |
| **Diseño / Design** | Tema gamer (oscuro + acentos neón), **Orbitron** (display) + **Inter** (body), 100% responsive |
| **Tema / Theme** | Modo oscuro/claro con Alpine.js, `localStorage`, sin FOUC |
| **Animaciones** | GSAP + ScrollTrigger: hero escalonado, reveal en scroll, micro-interacciones hover |
| **Accesibilidad** | `prefers-reduced-motion`, ARIA labels, focus visible, HTML semántico |
| **Rendimiento / Performance** | WhiteNoise (estáticos comprimidos + caché), caché de consultas y páginas, SQLite WAL mode |
| **Admin** | Inlines para imágenes/especificaciones, filtros, búsqueda, slugs auto-generados |

---

## 🛠 Stack Tecnológico / Tech Stack

| Capa / Layer | Tecnología / Technology | Versión / Version |
|---|---|---|
| Backend | Python, Django | 3.14, 5.2 |
| Base de datos | SQLite (dev) → PostgreSQL (prod) | — |
| Frontend | Django Templates + Tailwind CSS (CLI) | 3.x |
| Interactividad | Alpine.js | 3.x |
| Animaciones | GSAP + ScrollTrigger | 3.x |
| Imágenes | Pillow | — |
| Config | python-decouple (`.env`) | — |
| Estáticos | WhiteNoise (compresión + caché) | 6.x |
| Contenedores | Docker + Docker Compose | — |
| Testing | Django TestCase | — |

---

## 📁 Estructura del Proyecto / Project Structure

```
vexor-gaming/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── tailwind.config.js
├── package.json
├── postcss.config.js
├── Dockerfile
├── docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── entrypoint.sh
│   └── .dockerignore
├── vexor/                   # Configuración Django
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── catalog/             # App principal (Catálogo y Tienda)
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── admin.py
│   │   ├── urls.py
│   │   ├── tests.py
│   │   ├── context_processors.py
│   │   ├── templatetags/
│   │   │   └── catalog_tags.py
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── populate_test_data.py   # Poblar datos de prueba
│   │   │       └── fetch_product_images.py
│   │   └── migrations/
│   ├── cart/                # Carrito de compras
│   ├── wishlist/            # Lista de deseos
│   ├── accounts/            # Cuentas de usuario
│   └── staff/               # Panel de staff
├── templates/
│   ├── base.html
│   ├── 404.html
│   ├── 500.html
│   ├── partials/
│   │   ├── navbar.html
│   │   ├── footer.html
│   │   └── product_card.html
│   └── catalog/
│       ├── home.html
│       ├── shop.html
│       └── product_detail.html
├── static/
│   ├── css/
│   │   ├── input.css
│   │   └── output.css       # Generado (no versionado)
│   ├── js/
│   │   ├── theme.js
│   │   ├── animations.js
│   │   └── main.js
│   └── img/
├── media/                   # Ignorado en git (subidas de usuarios)
├── staticfiles/             # Generado por collectstatic (no versionado)
└── fixtures/
    └── initial_data.json    # Datos de ejemplo
```

---

## 🚀 Instalación / Installation

### Prerrequisitos / Prerequisites

- **Python 3.12+**
- **Node.js 18+** (para Tailwind CLI / for Tailwind CLI)
- **Git**
- **Docker** (opcional / optional)

### 1. Clonar y crear entorno virtual / Clone & create venv

```bash
git clone <repo-url>
cd vexor-gaming

# Crear venv
python -m venv venv

# Activar
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Linux/macOS:
source venv/bin/activate
```

### 2. Instalar dependencias Python / Install Python dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configurar variables de entorno / Configure environment variables

```bash
cp .env.example .env
# Edita .env con tus valores
# Generar SECRET_KEY:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 4. Instalar y compilar Tailwind CSS / Install & compile Tailwind CSS

```bash
npm install
npm run build           # Genera static/css/output.css (minificado)
npm run dev             # Modo observador (recompila al cambiar templates)
```

> ⚠️ `static/css/output.css` está en `.gitignore`. **Siempre ejecuta `npm run build` después de clonar o al modificar CSS/templates.**

### 5. Base de datos y datos de prueba / Database & test data

```bash
python manage.py migrate

# Opcional: poblar con productos de prueba
python manage.py populate_test_data
```

### 6. Crear superusuario (opcional) / Create superuser (optional)

```bash
python manage.py createsuperuser
```

### 7. Ejecutar servidor de desarrollo / Run development server

```bash
python manage.py runserver
```

**URLs:**
- 🌐 Sitio: http://127.0.0.1:8000/
- 🔧 Admin: http://127.0.0.1:8000/admin/

---

## 🐳 Despliegue con Docker / Docker Deployment

### Desarrollo

```bash
# Desde la raíz del proyecto
docker-compose up --build

# Detener
docker-compose down
```

### Producción

```bash
# Usar la configuración de producción
DJANGO_SETTINGS_MODULE=vexor.settings.production docker-compose up --build
```

El contenedor ejecuta migraciones y `collectstatic` automáticamente al iniciar.

**Acceder en:** http://localhost:8000

---

## ⚡ Optimizaciones de Rendimiento / Performance Optimizations

| Optimización | Descripción |
|---|---|
| **WhiteNoise** | Sirve archivos estáticos comprimidos (gzip/brotli) con caché del navegador (1 año) |
| **Caché de consultas** | Categorías del navbar, carrito y wishlist en caché local (5 min / 1 min) |
| **Caché de páginas** | Home y shop cacheadas 2 minutos (varían por cookie de sesión) |
| **SQLite WAL mode** | Lectura concurrente mejorada, menos bloqueos de escritura |
| **select_related / prefetch_related** | Reduce consultas N+1 en productos, categorías y marcas |
| **select_related('brand', 'category')** | Joins eficientes para evitar consultas adicionales por producto |

---

## 🔄 Flujo de Desarrollo / Daily Development Workflow

```powershell
# Terminal 1 - Tailwind watch mode
npm run dev

# Terminal 2 - Django runserver
python manage.py runserver
```

- Cambios en Python: Django recarga automáticamente.
- Cambios en `input.css` / templates: Tailwind regenera `output.css` al instante.

---

## ✅ Verificación Rápida / Quick Verification

```bash
# Ejecutar tests
python manage.py test

# Compilar Tailwind (verifica errores)
npm run build

# Revisar sistema de Django
python manage.py check

# Poblar datos de prueba
python manage.py populate_test_data
```

---

## 🗺 Roadmap por Fases / Roadmap

| Fase | Estado | Enfoque | Apps |
|---|---|---|---|
| 1 | ✅ Completa | Catálogo y Tienda | `catalog` |
| 2 | 🔄 En progreso | Cuentas, Carrito, Favoritos | `accounts`, `cart`, `wishlist` |
| 3 | ⏳ Planificada | Checkout simulado y Pedidos | `orders`, `payments` |
| 4 | ⏳ Planificada | Panel Admin Avanzado | `dashboard` |
| 5 | ⏳ Planificada | Armador de PC y Comparador | `pcbuilder`, `compare` |
| 6 | ⏳ Planificada | Reseñas, Cupones, Notificaciones | `reviews`, `coupons`, `notifications` |

---

## 🔒 Seguridad / Security

- `SECRET_KEY` y `DEBUG` en `.env` (nunca en código)
- `ALLOWED_HOSTS` configurado por entorno
- Protección CSRF, XSS, Clickjacking (middleware Django)
- Password validators habilitados
- Headers de seguridad (`X-Frame-Options: DENY`, `X-Content-Type-Options`, `Referrer-Policy`)
- Archivos estáticos servidos por WhiteNoise (comprimidos y con caché)

---

## 📋 Comandos Útiles / Cheatsheet

```bash
# Django
python manage.py runserver
python manage.py shell
python manage.py migrate
python manage.py makemigrations
python manage.py createsuperuser
python manage.py collectstatic --noinput
python manage.py check --deploy
python manage.py test
python manage.py populate_test_data   # Datos de prueba

# Tailwind / Node
npm install
npm run dev          # Watch mode
npm run build        # Build minificado
npm run build:prod   # Build producción

# Docker
docker-compose up --build
docker-compose down
docker-compose logs -f

# Git
git status
git add -A
git commit -m "feat: descripción"
git push
```

---

## 🤝 Contribuir / Contributing

1. Fork del repo
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Commit con mensajes convencionales: `feat: add brand filter`
4. Push y abre un Pull Request

**Estándares:**
- Python: `black`, `isort`, `ruff`
- JS/CSS: `prettier`
- Commits: [Conventional Commits](https://www.conventionalcommits.org/)

---

## 📝 Licencia / Licencia

**MIT License** – Libre para uso personal y comercial. Ver `LICENSE` para detalles.

---

## 👨‍💻 Autor / Author

**Manuel Rojas** – Full Stack Developer  
🔗 [Portfolio](#) · [LinkedIn](#) · [GitHub](#)

---
*Última actualización: 2026-12-04*
