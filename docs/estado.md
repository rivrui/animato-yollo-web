# Estado · 12 de diciembre de 2026

Etapa inicial, 40 % estimado. La rama contiene la estructura y el contenido base. Faltan recursos visuales, bloqueo completo del formulario, edición documentada y ambas validaciones. No hay archivos de logotipo. Siguiente paso: implementación local.

## Implementación · 70 %
Actualizados index.html, styles.css, main.js y netlify.toml. Añadidas siete ilustraciones en assets/. Formulario inerte, sin integración de envío. Cinco pruebas originales y sintaxis de JavaScript correctas. Siguen pruebas ampliadas y Chromium.

## Validación inicial · 85 %
Ocho pruebas técnicas correctas. Chromium bloqueó file:// por política del entorno. Cambié a HTTP de bucle local. Corregí el recurso de icono ausente y sustituí la flecha que no se renderizaba. Se verificaron los cinco anchos sin desbordamiento. Siguiente paso, repetir sobre el ZIP extraído.

## Cierre local · 12 de diciembre de 2026 · 95 % estimado
La entrega local y las dos rondas están completas. El 5 % restante corresponde a identidad definitiva y revisión del propietario. La publicación y la activación del formulario quedan fuera de esta entrega.

- Ronda 1 repetida. Pasaron 8 de 8 pruebas de tests/test_site.py y tests/test_release.py, node --check main.js y comprobación de formato con Prettier. Revisados destinos, recursos, semántica, restricciones CSP y bloqueo del formulario. Las cabeceras de netlify.toml se comprobaron en configuración, no en producción.
- Ronda 2 repetida con tests/browser.py sobre la descarga extraída y servida por HTTP local. Chromium, anchos 320, 390, 768, 1440 y 1920 px, altura 900. Sin errores de consola, desbordamiento horizontal ni infracciones automáticas de axe en la vista inicial. Navegación, Escape en menú móvil, detalles, 11 cotizaciones, reinicio de asunto y bloqueo de envío correctos. Cinco PNG completos en la entrega. No es una auditoría manual integral de accesibilidad.
- Herramientas y archivos adicionales en tools/editar.py, docs/edicion.md y .gitignore. Cambio de nombre probado en copia. CMS evaluado sin activar. Inglés preparado sin traducción publicada.
- Siguiente acción del propietario cuando corresponda: revisar la vista previa y aportar el logotipo original. Pendientes razón social, domicilio, revisión legal, configuración de recepción y datos de canales. Sin gastos ni despliegue. La prueba de Netlify sigue reservada. No se ha enviado correo.
