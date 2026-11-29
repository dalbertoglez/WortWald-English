# WortWald English 60 — Advanced Precision Edition

Base V59. Revisión estructural y correcciones selectivas B1–C2; no se ha modificado la promoción, las condiciones de aprobación, Firebase ni las notas culturales y de contexto. El diccionario y los IDs curriculares se conservan.

## Publicación

- Para un repositorio en V59, descomprimir `WortWald_English_60_PWA_SOLO_CAMBIOS.zip` sobre su raíz, sobrescribiendo los archivos del paquete, subir a GitHub y recargar la PWA con conexión. El `docs/sw.js` cambia la caché a v60.
- Para un repositorio aún en V57, usar `WortWald_English_60_PWA_SOLO_CAMBIOS_DESDE_57.zip`, que acumula V58–V60. No aplicar ambos paquetes.
- El ZIP completo contiene el código y `docs/`. No sobrescribir una configuración Firebase personalizada con la plantilla del ZIP completo; los diferenciales no la incluyen. No es necesario volver a desplegar reglas Firestore.
- Para probar sin instalación, abrir el HTML compacto en un navegador moderno compatible con DecompressionStream. Para reconstruir desde el código fuente, `bash build.sh` (Python 3); para probar el navegador, `python tests/validate60.py` con Playwright/Chromium instalados.

## Revisión

- C1–C2: 136 fascículos, 8.146 apariciones léxicas, 174 fichas y 18.284 preguntas gramaticales anteriores. B1–B2: segunda pasada por 120 fascículos, 8.309 apariciones léxicas, 174 fichas y 35.613 preguntas.
- 8.005 filas de gramática intervenidas, en su mayoría indicaciones de sujeto, verbo o actividad. Las correcciones de cuantificadores y modalidad reparan variantes generadas que cambiaban el significado. No se afirma una revisión manual de cada fila.
- 21 nuevas preguntas avanzadas de precisión semántica (20 C2, 1 C1); 24 nuevas de lectura/escucha en 12 fascículos; 127 apariciones léxicas revisadas mediante 60 reglas de acepción; 73 planificaciones sincronizadas con la ruta efectiva.
- Los exámenes nuevos de B1–C2 excluyen preguntas dobles y las plantillas artificiales identificadas; los ejercicios dobles válidos permanecen en la práctica. Las cuotas y umbrales de promoción no cambian.
- Se preservan las notas y el contenido literario y de juegos. No se reevalúan los resultados anteriores.

## Límites

`src/audit60.json` contiene los cambios exactos, el inventario por nivel y las colisiones pendientes (mismo enunciado, distinta clave; muchas son opciones distintas válidas en preguntas cerradas, no errores confirmados). No se ha revisado manualmente cada definición, distractor, ejemplo o traducción, ni se ha certificado la correspondencia con el MCER. Se contabilizan por separado los ejemplos directos y los ejemplos bilingües ya existentes en metadatos. No se han probado cuentas Firebase reales ni dispositivos físicos. Consultar el resultado de las pruebas en `src/validation60.json` y `src/validation60_static.json`.
