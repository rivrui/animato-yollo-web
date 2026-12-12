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

## Validación de nueve servicios y distribución · 12 de diciembre de 2026

Base remota 2e48bd0, rama desarrollo-autonomo. Alcance local de esta etapa al 100 % tras las dos rondas y la regeneración de entregables.

- Se confirmó Optimización de Call Centers e Inteligencia de Datos en posición 05 con logo gris, entre Publicidad digital y Sitios web. Se corrigieron los acentos de color 05 a 09 y la cuadrícula de escritorio, ahora de tres por tres. El editor impide duplicar la opción reservada Diagnóstico general.
- Primera ronda. Pasaron 12 de 12 pruebas unittest, sintaxis de los tres JavaScript y formato de HTML, CSS y JS. Se sustituyó la lectura de opciones por expresión regular por análisis HTML y en navegador se contrastaron los valores reales para aceptar nombres con saltos de línea sin perder la verificación de orden. Actualizados tests/test_site.py, tests/test_release.py, tests/browser.py y tests/editor_check.py.
- Distribución. netlify.toml ya indica python3 tools/build_public.py y dist. El generador usa una lista explícita de 22 archivos y se ignora dist en Git. Se probó la reconstrucción con archivos ajenos y restos de una versión previa. El servidor local con las cabeceras de netlify.toml devolvió 404 para editor.html, editor.js, docs/estado.md, tests/test_site.py, entregables/fuentes.zip y tools/build_public.py.
- Segunda ronda. Chromium y Playwright a 320, 390, 768, 1440 y 1920 px de ancho, altura 900. Se probaron dist con cabeceras locales, el ZIP público extraído y la copia exportada desde el editor. En los tres casos pasaron navegación, Escape en móvil, desplegables, selección y asunto de correo para las 12 cotizaciones (9 servicios y 3 paquetes), reinicio general y bloqueo del formulario. Sin errores de consola ni desbordamiento horizontal. Axe no detectó infracciones en las vistas iniciales ni en el panel del editor en modos de texto e imagen a esos anchos. Es una comprobación automática, no una auditoría manual exhaustiva.
- Editor. Se comprobó restauración, modificación del servicio 05 con caracteres especiales, sincronización de la quinta cotización, cambio de imagen y descripción y descarga ZIP. La copia de prueba conservó exactamente las rutas de dist y solo variaron index.html y assets/concepto-1.webp. Se excluyó esta copia de la entrega.
- Entregables. ZIP público idéntico a dist, editor local con guía, fuentes, parche sobre 2e48bd0, cinco capturas del sitio y dos del editor. La captura editor-servicio.png muestra la quinta tarjeta seleccionada.
- Siguiente paso opcional del propietario, revisión visual. Continúan pendientes la aprobación legal y la configuración de recepción. No se envió correo, no se desplegó en Netlify ni se contrataron servicios. Las cabeceras en producción quedan sin verificar.

## Contacto comercial sin formulario · 12 de diciembre de 2026

Por decisión del propietario, se retiró por completo la maqueta de formulario de index.html. El contacto por correo animatoyollo@gmail.com es el único enlace mailto; se presenta como llamada a la acción destacada y mantiene la selección de los 9 servicios y 3 paquetes mediante un selector oculto solo como dato de compatibilidad con main.js y editor.js. El texto informativo sobre privacidad continúa marcado en revisión. CSP en netlify.toml mantiene form-action 'none'; no se añadió procesamiento de datos.

Se actualizaron tests/test_release.py y tests/browser.py para verificar ausencia de formulario y funcionamiento de cotizaciones. Comprobaciones estáticas hechas en código remoto: 12 intereses coinciden con las 13 opciones (incluido diagnóstico general), sin IDs duplicados, sin anclas rotas, un solo mailto, sin controles submit y sin manejador de envío. No se han ejecutado todavía las pruebas Python ni Chromium sobre esta versión; los ZIP y capturas anteriores siguen sin estos cambios. No ha habido otro despliegue Netlify ni modificaciones en main. Pendiente regenerar entregables y repetir ambas rondas antes de la siguiente publicación autorizada.
