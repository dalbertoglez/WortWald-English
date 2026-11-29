# WortWald English 56 — Literary Classics Edition

Base: V55 Soft Ruby. 105 nuevos fragmentos, 315 preguntas, 5 nuevas obras en el catálogo, 12 obras fuente. Total: 234 fragmentos, 724 preguntas y 35 obras. Los 129 fragmentos y 409 preguntas de V55 permanecen exactamente iguales. Los nuevos fragmentos conservan ID estable `v56-*`; no se cambia el almacenamiento local, la identidad de instalación, Firebase, las reglas de sesión única ni otros contenidos educativos.

## Instalar la actualización PWA

1. Haz una copia de tu repositorio V55 y exporta el progreso de prueba desde Configuración.
2. Descomprime `WortWald_English_56_PWA_SOLO_CAMBIOS.zip` sobre la raíz del repositorio, manteniendo rutas y aceptando sustituir los archivos existentes. `docs/index.html`, `docs/sw.js` y `docs/manifest.webmanifest` son los únicos archivos web modificados. Los demás son fuentes y documentación de la edición.
3. No sustituyas tu `docs/firebase-config.json`. No hay cambios en `firestore.rules` ni en la configuración Firebase. Haz commit y push a la rama de GitHub Pages.
4. Abre la PWA con conexión; comprueba el nombre V56. Si todavía aparece V55, cierra las ventanas de la PWA y vuelve a abrir para permitir la actualización del service worker. La caché cambia de `wwenglish01-v55` a `wwenglish01-v56`. No borres datos del sitio como primer recurso, porque eso puede eliminar progreso local.
5. En Repaso personalizado, abre «Literary English · Biblioteca» y revisa el catálogo. Marca Literary English en Minijuegos, selecciona niveles y practica con los fascículos ya estudiados. Las restricciones de progreso y los filtros se conservan. Puedes emplear el modo de pruebas (Configuración → Herramientas avanzadas) en un perfil de prueba para acceder a las lecturas sin haber completado los fascículos.

## Banco V56

- A2: 10 fragmentos / 30 preguntas; B1: 29 / 87; B2: 40 / 120; C1: 16 / 48; C2: 10 / 30. La clasificación MCER es una propuesta editorial, no una certificación externa.
- 105 preguntas de vocabulario, 82 de gramática, 66 de interpretación, 39 de comprensión y 23 de estilo. Todas con cuatro opciones y explicación.
- Doce obras fuente: Pride and Prejudice, A Christmas Carol, Treasure Island, Little Women, The Jungle Book, Gulliver's Travels, Robinson Crusoe, The Great Gatsby, The Hound of the Baskervilles, Great Expectations, Oliver Twist, Wuthering Heights.
- Las cinco incorporaciones al catálogo son The Great Gatsby, The Hound of the Baskervilles, Great Expectations, Oliver Twist y Wuthering Heights.
- Los textos son selecciones breves y se verificaron frente al PDF aportado, normalizando guiones y saltos de línea de maquetación. Dos erratas tipográficas de la edición se corrigen explícitamente y constan en `editorialCorrections` dentro de `src/literary56.json`. Las referencias corresponden a páginas del PDF, no necesariamente a la numeración de otras ediciones. El enlace de lectura puede abrir una edición alternativa de Project Gutenberg, no el PDF aportado. Las preguntas y explicaciones están redactadas para cada selección, con algunos patrones gramaticales reutilizados y contextualizados.
- Los tres PDF 1984, Tarzan of the Apes y The Time Machine se dejan pendientes de revisión territorial y editorial. No se incluyen los PDFs completos ni portadas, maquetación, notas editoriales o imágenes. Algunos PDF de Planet eBook contienen avisos de licencia no comercial: antes de distribuir comercialmente V56 hay que comprobar los derechos de cada texto y edición en los países objetivo y cotejar los fragmentos con una edición cuyo uso comercial esté claro. El paquete no constituye autorización legal de publicación.

## Construir y comprobar

`bash build.sh` reconstruye V56 usando las fuentes y el banco curado `src/literary56.json`, sin necesitar los PDFs ni conexión. Para reproducir la preparación editorial a partir de los PDF originales, extrae Libros.zip y ejecuta `python3 src/prepare56.py /ruta/a/los/pdfs` (requiere PyMuPDF). El script verifica correspondencia de textos y términos, y genera el mismo banco. No es necesario para la construcción normal.

`src/audit56.json` contiene los recuentos, comprobaciones estáticas y el resultado de la prueba de navegador disponible. La validación no equivale a una auditoría pedagógica externa, prueba de Firebase real o revisión comercial de derechos. Antes de publicar comercialmente, revisar dificultad y distractores, probar sesión única en dos dispositivos y confirmar recuperación del progreso. 
