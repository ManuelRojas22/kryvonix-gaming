# Guía de Uso

Esta documentación explica cómo utilizar la aplicación una vez instalada.

## Iniciar la aplicación

Entorno de desarrollo:

```bash
npm run dev
```

Entorno de producción:

```bash
npm run build
npm start
```

## Comandos disponibles

| Comando | Descripción |
|---------|-------------|
| `npm run dev` | Inicia el servidor de desarrollo con recarga en caliente |
| `npm run build` | Genera una versión optimizada para producción |
| `npm start` | Ejecuta la aplicación en modo producción |
| `npm test` | Ejecuta la suite de pruebas |
| `npm run lint` | Analiza el código con ESLint |

## Flujo de trabajo típico

1. Inicia el servidor de desarrollo con `npm run dev`.
2. Abre el navegador en `http://localhost:3000`.
3. Realiza los cambios en el código fuente.
4. Los cambios se reflejan automáticamente gracias al hot reload.
5. Cuando termines, ejecuta `npm run lint` y `npm test` para verificar que todo está correcto.
6. Haz commit de tus cambios y sube la rama.

## Variables de entorno principales

Consulta el archivo `.env.example` para ver la lista completa de variables disponibles.

## Soporte

Si encuentras algún problema, abre un issue describiendo los pasos para reproducirlo.
