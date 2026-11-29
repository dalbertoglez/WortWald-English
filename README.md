# WortWald English 55 — Soft Ruby

Actualización visual sobre V54. Suaviza el fondo de la cabecera de ejercicios sin perder contraste; conserva todos los contenidos, progreso, PWA y Firebase. No se recibió el ZIP de libros: la ampliación literaria queda pendiente. Se incluye una auditoría estructural del banco literario en `src/audit55.json`.

Consulta `GUIA_ACTUALIZACION_V55.md` para publicar, comprobar la actualización y revisar las limitaciones. Para reconstruir, ejecuta `bash build.sh` (Python 3). Este script genera el compacto V55 y actualiza `docs/index.html` sin alterar la configuración Firebase.

## Histórico V54

# WortWald English 54 — Ruby Edition

Versión basada en el repositorio V53 entregado. Conserva los 326 fascículos, diccionario, progreso local, perfiles, exámenes, aventuras y textos literarios originales. Véase `GUIA_ACTUALIZACION_V54.md` para publicación y sesión única. La documentación V53 se conserva en `src/README53.md` y `GUIA_FIREBASE_PWA53.md` como referencia histórica.

## Cambios V54

- Barra de ejercicios con degradado rubí, controles adaptables, contraste y pista de progreso en una fila propia.
- Avisos en línea, controles inferiores en el flujo de las aventuras y Literary English, indicadores de misión y ruta alternativa, retroalimentación visible.
- Cuenta Google con una sesión conectada a la vez mediante documento de sesión, escucha en tiempo real, verificación en transacción y reglas nuevas. Conserva las copias locales.
- Modo de pruebas al final de Configuración, dentro de Herramientas avanzadas; desaparece del menú principal, conserva el aviso mientras esté activo.
- Literary English: 12 preguntas nuevas de interpretación, gramática, estilo y evidencia; 409 preguntas en 30 obras; 129 fragmentos conservados. Tipografía de lectura, tamaño regulable, fuente original y explicación de respuesta.
- PWA v54 con los mismos identificadores de instalación, iconos y configuración Firebase.

## Construcción

Ejecutar `bash build.sh` (Python 3). Construye `src/WortWald_English_54.html` y `WortWald_English_54_COMPACTO.html`, y copia el compacto a `docs/index.html`. No se necesita red ni se sobrescribe `docs/firebase-config.json`. Los archivos `src/base52.html.gz`, `branches53.tsv`, `outcomes53.tsv`, `version53.js`, `style53.css`, `session54.js`, `cloud54.js`, `ui54.js`, `style54.css`, `literary54.tsv` y `build54.py` son las fuentes de la edición. Los archivos V53 se conservan para trazabilidad.

La edición autónoma permite jugar localmente; el inicio con Google requiere publicación HTTPS y Firebase configurado. No se ha compilado APK ni instalador nativo.
