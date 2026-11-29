# WortWald English 58 — Foundations & Natural English

## Actualización desde V57
Descomprime `WortWald_English_58_PWA_SOLO_CAMBIOS.zip` en la raíz del repositorio V57, conservando las rutas y sustituyendo los archivos existentes. Publica los cambios en GitHub. La PWA usa `docs/index.html`, `docs/sw.js` y `docs/manifest.webmanifest`. Una vez publicada, cierra y vuelve a abrir la aplicación para que se active la nueva caché; si se mantiene la anterior, recarga con conexión. No borres los datos locales de la aplicación para actualizarla. No se modifican las reglas ni la configuración de Firebase.

## Cambios
- Alcance A1–A2: 70 fascículos (33 A1 y 37 A2), 7.505 entradas de vocabulario y 132 fichas de gramática examinadas estructuralmente.
- 316 entradas léxicas distintas con ejemplos bilingües preparados; 407 apariciones nuevas y 5 revisadas en los fascículos. Se conservan las entradas e identificadores anteriores.
- 140 preguntas contextualizadas (70 lecturas y 70 escuchas) con cuatro opciones, respuesta y explicación. Se incorporan al banco de cada fascículo y se priorizan en el muestreo correspondiente.
- 83 reglas de acepción; 108 apariciones de entradas anotadas. Alternativas restringidas al significado preguntado; no se trasladan indiscriminadamente al dictado ni a las consignas de forma exacta.
- 26 planificaciones de gramática sincronizadas con la ruta efectiva (incluida una diferencia de orden). No se cambia el orden de los fascículos ni los requisitos de desbloqueo.
- 17.713 filas gramaticales revisadas estructuralmente. Correcciones de respuestas one/ones, imperativos incoherentes, contextos insuficientes, indicaciones de verbo/adjetivo y ejemplos. Véase `src/audit58.json` para el detalle de las reglas y reparaciones; los grupos de posibles ambigüedades son candidatos a revisión, no errores confirmados.
- Filtros conservadores de dificultad y de contextos artificiales para A1–A2; se conserva el contenido complementario. No constituyen una clasificación oficial MCER.
- Se mantiene el motor de calificaciones de V57, el aprobado informativo sin promoción, los mínimos por destreza y las funciones de promoción. Las preguntas nuevas o revisadas pueden aparecer en nuevos intentos; no se recalifican intentos históricos.

## Reconstrucción y comprobaciones
`bash build.sh` reconstruye el HTML compacto y `docs/index.html` usando Python 3 y las fuentes incluidas. Los scripts `tests/validate58_legacy.py` y `tests/validate58.py` ejecutan regresiones con Playwright/Chromium; se usa almacenamiento simulado, no una cuenta real. Resultados y muestras en `src/validation58_legacy.json`, `src/validation58_new.json`, `src/sample58_A1.json`.

## Límites
La auditoría es estructural, con mejoras lingüísticas seleccionadas y reglas reproducibles; no es una revisión manual exhaustiva. Quedan 5.111 apariciones léxicas A1/A2 sin ejemplo bilingüe. No se certifica el nivel de cada pregunta ni se han verificado todas las voces de síntesis, la sincronización de Firebase real o la instalación PWA en equipos físicos. Se recomienda probar una sesión normal y un examen general A1/A2 antes de la publicación comercial.
