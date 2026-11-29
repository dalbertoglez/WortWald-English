# WortWald English 59 — Intermediate Quality Edition

Base de desarrollo: V58. El ZIP diferencial está calculado contra la **V57**, no contra la V58. Incluye acumulativamente los cambios de ambas versiones. No sobrescribe `docs/firebase-config.json`, ni las reglas de Firestore. Mantiene el identificador de instalación PWA, las claves de progreso y las reglas de promoción.

## Instalación sobre V57

1. Haz una copia de tu repositorio y del progreso del usuario.
2. Descomprime `WortWald_English_59_PWA_SOLO_CAMBIOS_DESDE_57.zip` en la raíz del repositorio, sustituyendo los archivos que coincidan. No borres la carpeta `docs` ni tu configuración Firebase.
3. Publica el repositorio como hasta ahora. El service worker utiliza `wwenglish01-v59` para renovar la caché.
4. Abre la PWA con conexión y recarga. Verifica la versión 59 y que el progreso anterior se conserva. Si queda una versión antigua, cierra las ventanas de la PWA y vuelve a abrirla. Evita borrar almacenamiento de usuario.

## Cambios V59

- Revisión estructural de 120 fascículos B1–B2, 8.309 apariciones léxicas, 174 fichas gramaticales y 35.613 preguntas de gramática.
- 59 ejemplos bilingües añadidos, 3 revisados, 36 reglas léxicas revisadas que afectan a 65 apariciones del vocabulario.
- 46 preguntas nuevas de lectura y escucha repartidas en 23 fascículos. Conservan identificadores nuevos y únicos; se da prioridad en el muestreo a situaciones comunicativas.
- 14.182 preguntas gramaticales editadas sistemáticamente: verbos explícitos, pronombres, concordancia, formas de discurso referido, contextos y 2 soluciones corregidas. Estas intervenciones no equivalen a revisión humana individual.
- 6 planificaciones sincronizadas con la ruta efectiva, sin alterar el orden o los requisitos de desbloqueo.
- Filtros conservadores de B1 para construcciones avanzadas y contextos metalingüísticos artificiales. No constituyen una clasificación oficial MCER.
- Se retira el panel y el botón de práctica de vocabulario complementario. Se conservan las entradas de consulta, identificadores y sesiones anteriores; no se convierten en objetivos curriculares.
- Auditoría de notas culturales y de contexto A1–C2, sin cambios de contenido. Véase `AUDITORIA_NOTAS_V59.md` y `src/audit59_notes.json`.

## Reconstrucción

Desde el proyecto completo, ejecuta `bash build.sh` con Python 3. Genera el HTML compacto, actualiza `docs/index.html` y mantiene la configuración Firebase. Los informes detallados están en `src/audit59.json`, `src/audit59_notes.json` y `src/validation59.json`. `tests/validate59.py` usa Playwright y Chromium.

## Limitaciones

Los 569 grupos de consignas idénticas con distintas respuestas detectados antes de los cambios son candidatos a revisión, no necesariamente errores si las opciones delimitan la respuesta. Quedan 7.041 apariciones léxicas B1–B2 sin ejemplo bilingüe propio. No se ha certificado el nivel MCER de todas las preguntas, ni se ha comprobado con fuentes externas cada nota cultural. La auditoría de notas no modifica su contenido. No se han probado cuentas Firebase reales, dispositivos físicos ni la instalación PWA en producción.
