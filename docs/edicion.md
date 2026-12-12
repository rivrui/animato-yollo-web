# Edición local

La página usa HTML estático. No requiere una cuenta ni una compilación. Desde la raíz, inicia `python -m http.server 3031 --bind 127.0.0.1` y abre el puerto 3031 de tu equipo en el navegador. Para la descarga, descomprime el ZIP primero. Puedes abrir index.html directamente si el navegador permite archivos locales.

## Textos e imágenes

1. Busca el texto en index.html por sección o usa `python tools/editar.py "Branding e identidad visual" "Identidad visual"`. Revisa todas las coincidencias. Repite con `--guardar` para escribir el cambio y sincronizar data-interest. Usa fragmentos de una línea. Edita metadatos, correo y textos con etiquetas en HTML directamente.
2. Sustituye assets/concepto-1.webp hasta concepto-6.webp en el orden del portafolio (900 × 540). Conserva nombres y formato. El texto ocupa la izquierda. Las imágenes actuales son decorativas. Si transmiten información adicional, completa alt en index.html. El corazón pulso.webp es una ilustración cuadrada y el icono temporal. El nombre en la cabecera sustituye al logotipo pendiente.
3. Comprueba `git diff`, ejecuta `python -m unittest discover tests` y revisa el sitio antes de guardar un commit. No publiques automáticamente.

Para inglés, copia index.html como en.html junto al original. Traduce contenido, metadatos, atributos data del body, etiquetas accesibles, opciones y data-interest coincidentes. Usa lang="en", conserva identificadores y rutas, y añade enlaces recíprocos de idioma solo cuando se revise la traducción. El JS comparte la lógica y toma sus textos del HTML.

## Administración y privacidad

Decap CMS es de código abierto y permite editar colecciones y medios mediante Git. Requeriría migrar el contenido a archivos estructurados, generar HTML y configurar OAuth con un servicio de autenticación seguro. No se ha comprobado alojamiento gratuito para ese servicio ni se han conectado cuentas. Se conserva la edición local. Si se adopta después, limitar permisos al repositorio, exigir MFA, revisar cambios en rama y mantener secretos del lado servidor. No incluir tokens en el navegador.

Mantener el formulario inerte y sin destino hasta aprobar el aviso de la persona moral, definir el tratamiento de datos y configurar y probar el receptor. Revisar entonces las dos políticas form-action y los controles desactivados. Mantener oculto channels hasta verificar los destinos.

## Validación reproducible

Desde la raíz usa `node --check main.js` y las pruebas unittest anteriores. Con el servidor local activo, Chromium en /usr/bin/chromium, Playwright para Python y axe-core instalado localmente, ejecuta `python tests/browser.py /tmp/capturas /ruta/a/axe.min.js`. Las capturas se regeneran. No se envía correo ni información del formulario.
