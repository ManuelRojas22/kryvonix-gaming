# Guía de Instalación

Sigue estos pasos para poner el proyecto en marcha en tu máquina local.

## Requisitos previos

- Node.js >= 18
- npm o yarn
- Git

## Pasos de instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/tu-usuario/tu-repo.git
   cd tu-repo
   ```

2. Instala las dependencias:

   ```bash
   npm install
   ```

   o con yarn:

   ```bash
   yarn install
   ```

3. Configura las variables de entorno:

   Crea un archivo `.env` a partir de `.env.example`:

   ```bash
   cp .env.example .env
   ```

   Edita `.env` con tus valores.

4. Inicia el entorno de desarrollo:

   ```bash
   npm run dev
   ```

## Verificación

Abre `http://localhost:3000` en tu navegador. Deberías ver la aplicación funcionando.

## Solución de problemas

| Problema | Solución |
|----------|----------|
| `command not found: npm` | Instala Node.js desde https://nodejs.org |
| Puerto 3000 en uso | Cambia el puerto en `.env` o cierra el proceso que lo ocupa |
| Errores de dependencias | Borra `node_modules` y `package-lock.json`, luego ejecuta `npm install` |
