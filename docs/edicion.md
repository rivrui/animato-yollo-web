# Editor visual local

Descarga y descomprime entregables/editor-local.zip o usa la raíz del repositorio. Necesitas Python 3 y un navegador Chromium reciente. El editor funciona sin cuentas, sin servicios externos y sin conexión a Internet.

1. Abre una terminal dentro de la carpeta descomprimida y ejecuta `python -m http.server 3031 --bind 127.0.0.1` (en Windows también puedes usar `py` en lugar de `python`). Si el puerto está ocupado, elige otro y cambia el número también en la dirección.
2. Abre `http://127.0.0.1:3031/editor.html`. Usa los selectores de sección y contenido o pulsa un texto en la vista previa. El título principal se edita por fragmentos. Los nombres de servicios y paquetes actualizan también las cotizaciones. Mantén nombres distintos y evita campos vacíos.
3. Para cambiar una imagen, selecciona Portafolio y luego Imagen de… o pulsa el fondo de la tarjeta. Admite PNG, JPEG y WebP de hasta 5 MB. Se convierte en WebP con lado mayor de hasta 1800 px. Usa preferentemente 900 × 540 y revisa el encuadre. Completa la descripción si aporta información relevante. Logotipos, favicon, formulario, aviso legal y etiquetas de concepto permanecen protegidos.
4. Restaurar elemento recupera el valor de partida. Descarga el ZIP antes de cerrar o recargar. No hay guardado automático. La vista previa sirve para editar, con los scripts del sitio desactivados. Para comprobar navegación y cotizaciones, extrae el ZIP en otra carpeta y abre index.html. Detén el servidor con Ctrl+C.
5. El ZIP exportado contiene el sitio estático. Para seguir editando, copia su index.html y assets/concepto-*.webp sobre una copia del paquete del editor. Conserva el original como respaldo.

**Publicar los cambios requiere GitHub.** La descarga no altera archivos de origen, envía datos ni publica. Para actualizar la rama, revisa los archivos exportados, valida la página y envía los cambios a desarrollo-autonomo con Git. La publicación web requiere autorización aparte.

## Prueba del editor

Con el servidor local activo en la raíz del repositorio, Playwright para Python y Chromium instalados, ejecuta `python tests/editor_check.py http://127.0.0.1:3031/ /tmp/prueba-editor`. La prueba crea una exportación de ejemplo en la carpeta indicada. No uses esa copia para publicar.

## Edición manual

La página usa HTML estático. No requiere una cuenta ni una compilación. Desde la raíz, inicia `python -m http.server 3031 --bind 127.0.0.1` y abre el puerto 3031 de tu equipo en el navegador. Para la descarga, descomprime el ZIP primero. Puedes abrir index.html directamente si el navegador permite archivos locales.

## Textos e imágenes

1. Busca el texto en index.html por sección o usa `python tools/editar.py "Branding e identidad visual" "Identidad visual"`. Revisa todas las coincidencias. Repite con `--guardar` para escribir el cambio y sincronizar data-interest. Usa fragmentos de una línea. Edita metadatos, correo y textos con etiquetas en HTML directamente.
2. Sustituye assets/concepto-1.webp hasta concepto-6.webp en el orden del portafolio (900 × 540). Conserva nombres y formato. El texto ocupa la izquierda. Las imágenes actuales son decorativas. Si transmiten información adicional, completa alt en index.html. Los originales en assets/brand/ se conservan sin retoques. El verde aparece en portada y cabecera. El favicon es favicon.png de 64 × 64 px.
3. Comprueba `git diff`, ejecuta `python -m unittest discover tests` y revisa el sitio antes de guardar un commit. No publiques automáticamente.

Para inglés, copia index.html como en.html junto al original. Traduce contenido, metadatos, atributos data del body, etiquetas accesibles, opciones y data-interest coincidentes. Usa lang="en", conserva identificadores y rutas, y añade enlaces recíprocos de idioma solo cuando se revise la traducción. El JS comparte la lógica y toma sus textos del HTML.

## Administración y privacidad

Decap CMS es de código abierto y permite editar colecciones y medios mediante Git. Requeriría migrar el contenido a archivos estructurados, generar HTML y configurar OAuth con un servicio de autenticación seguro. No se ha comprobado alojamiento gratuito para ese servicio ni se han conectado cuentas. Se conserva la edición local. Si se adopta después, limitar permisos al repositorio, exigir MFA, revisar cambios en rama y mantener secretos del lado servidor. No incluir tokens en el navegador.

Mantener el formulario inerte y sin destino hasta aprobar el aviso de la persona moral, definir el tratamiento de datos y configurar y probar el receptor. Revisar entonces las dos políticas form-action y los controles desactivados. Mantener oculto channels hasta verificar los destinos.

## Validación reproducible

Desde la raíz usa `node --check main.js` y las pruebas unittest anteriores. Con el servidor local activo, Chromium en /usr/bin/chromium, Playwright para Python y axe-core instalado localmente, ejecuta `python tests/browser.py /tmp/capturas /ruta/a/axe.min.js`. Las capturas se regeneran. No se envía correo ni información del formulario.

## Distribución pública

Ejecuta `python3 tools/build_public.py` desde la raíz. La herramienta vuelve a crear dist a partir de una lista de archivos permitidos. No guardes cambios manuales en esa carpeta. La configuración de netlify.toml usa ese comando y limita la publicación a dist. No es necesario desplegar para validar.

El servicio 05 se encuentra entre Publicidad digital y Sitios web. El editor enlaza cada uno de los nueve servicios y tres paquetes con su cotización según el orden. Diagnóstico general es una opción adicional reservada. Prueba la descarga y revisa las doce cotizaciones antes de incorporar cambios.

Para validar el sitio sin exponer el editor, inicia `python -m http.server 3032 --bind 127.0.0.1 --directory dist`. La prueba acepta la dirección como tercer argumento, por ejemplo `python tests/browser.py /tmp/capturas /ruta/a/axe.min.js http://127.0.0.1:3032/`. El servidor simple no reproduce las cabeceras de Netlify.
