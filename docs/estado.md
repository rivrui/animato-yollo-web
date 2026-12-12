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

## Integración de identidad · 12 de diciembre de 2026
Recibidos 11 originales y favicon en assets/brand/. Integración en index.html y styles.css. Se resuelve la falta de logotipo de la etapa anterior. En curso, editor y validación de la entrega renovada.

## Cierre de identidad y editor · 12 de diciembre de 2026
100 % del alcance solicitado en esta etapa. Identidad original, edición visual local, exportación, dos rondas y entregables verificados. Esta cifra excluye la puesta en producción.

- Integridad. Los 11 WebP y el PNG de 64 × 64 coinciden byte a byte con animato-identidad.zip. Verde en cabecera y portada y ocho variantes en orden de servicio.
- Editor. editor.html, editor.css, editor.js, seleccion.css y zip.js funcionan desde el equipo local. Guía actualizada en docs/edicion.md. No se requiere CMS. Sin guardado automático, credenciales ni publicación. Los cambios se conservan descargando el ZIP.
- Ronda 1. Pasaron 10 de 10 pruebas unittest de enlaces, archivos, marca, restricciones del editor, semántica, contacto y formulario. Sintaxis de main.js, editor.js y zip.js correcta. Verificación de políticas en archivos locales, sin despliegue.
- Ronda 2. Chromium con Playwright y axe-core a 320, 390, 768, 1440 y 1920 px, altura 900. Pasaron navegación, menú, detalles, 11 cotizaciones, bloqueo del formulario y ancho sin desbordamientos. Sin errores de consola ni infracciones automáticas detectadas en la vista inicial. Se repitió sobre el sitio extraído y una exportación con cambios de prueba. No sustituye una auditoría manual de accesibilidad.
- tests/editor_check.py. Se ajustó la automatización para interactuar desde el documento principal sin ejecutar scripts en el marco aislado. Probados selección visual, restauración, texto con caracteres especiales, nombre de servicio, cambio de imagen, descripción, descarga, integridad ZIP y conservación de los originales. Sin errores de consola en la repetición.
- entregables/ contiene animato-yollo.zip, editor-local.zip, fuentes.zip, parche de esta etapa sobre 75480eb y capturas de los cinco anchos y del editor. La exportación de prueba no se incluye.
- Siguiente acción para una etapa futura. Revisar la identidad y aprobar el aviso legal antes de configurar la recepción. El formulario sigue inerte y los canales sin datos, ocultos. Sin despliegue en Netlify ni contratación de servicios.

## Ampliación de servicios · 12 de diciembre de 2026
Añadido servicio 05 de optimización de call centers e inteligencia de datos, con logo gris, clasificación de quejas, indicadores operativos y cotización. Nueve servicios y doce opciones de cotización verificadas estáticamente. Formulario sigue inerte. Actualizado recuento esperado de pruebas. Pendiente repetir ambas rondas en navegador y regenerar ZIP y capturas; entregables anteriores no incluyen esta ampliación. Sin despliegue.
