# Guía de Contribución

¡Gracias por interesarte en contribuir a este proyecto! A continuación encontrarás las instrucciones para participar.

## Cómo contribuir

1. Haz un fork del repositorio.
2. Crea una rama a partir de `main`:

   ```bash
   git checkout -b feature/nombre-de-tu-rama
   ```

3. Realiza tus cambios.
4. Ejecuta las pruebas y el linter:

   ```bash
   npm run lint
   npm test
   ```

5. Haz commit de tus cambios siguiendo el estándar de commits convencionales:

   ```bash
   git commit -m "feat: descripción del cambio"
   ```

6. Sube tu rama:

   ```bash
   git push origin feature/nombre-de-tu-rama
   ```

7. Abre un Pull Request describiendo los cambios realizados.

## Estándar de commits

Se siguen los [Conventional Commits](https://www.conventionalcommits.org/):

| Tipo | Uso |
|------|-----|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de errores |
| `docs` | Cambios en la documentación |
| `style` | Formato, punto y coma, etc. (sin cambios de código) |
| `refactor` | Cambios de código que no corrigen errores ni añaden funcionalidades |
| `perf` | Mejoras de rendimiento |
| `test` | Añadir o corregir pruebas |
| `chore` | Tareas de mantenimiento |

## Código de conducta

Respeta a los demás colaboradores. Sé constructivo en las revisiones de código y mantén un tono amable y profesional.

## Reportar problemas

Si encuentras un bug, abre un issue con:

- Descripción clara del problema
- Pasos para reproducirlo
- Comportamiento esperado vs. comportamiento actual
- Capturas de pantalla (si aplica)
