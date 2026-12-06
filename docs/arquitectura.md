# Arquitectura del Proyecto

Este documento describe la estructura general y las decisiones de diseño del proyecto.

## Estructura de carpetas

```
src/
  components/   # Componentes reutilizables de la interfaz
  pages/        # Páginas principales de la aplicación
  services/     # Llamadas a APIs y servicios externos
  hooks/        # Hooks personalizados
  utils/        # Utilidades y funciones auxiliares
  styles/       # Estilos globales y temas
  types/        # Definiciones de tipos TypeScript
  config/       # Configuración de la aplicación
```

## Principios de diseño

1. **Separación de responsabilidades**: Cada capa tiene un propósito claro y bien definido.
2. **Componentes pequeños y reutilizables**: Los componentes deben hacer una sola cosa y hacerla bien.
3. **Tipado estricto**: Se utiliza TypeScript para tipar props, estados y respuestas de API.
4. **Estado predecible**: El estado de la aplicación se gestiona de forma centralizada cuando es necesario.

## Flujo de datos

```
Usuario -> Interfaz (Componentes) -> Hooks -> Servicios -> API externa
```

## Decisiones tecnológicas

- Lenguaje: TypeScript
- Gestión de estado: Context API / Zustand (según el caso)
- Estilos: CSS Modules / Tailwind CSS
- Pruebas: Jest + Testing Library

## Extensibilidad

Para añadir una nueva funcionalidad:

1. Crea los componentes necesarios en `src/components`.
2. Añade las páginas en `src/pages` si aplica.
3. Implementa los servicios en `src/services`.
4. Exporta los tipos relevantes en `src/types`.
