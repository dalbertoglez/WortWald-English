# WortWald English 64 — Learning Insights

## Instalación
Actualización desde V63: descomprime el ZIP diferencial en la raíz del repositorio V63, conserva las rutas y confirma los cambios en GitHub. No hay archivos que borrar. Se renueva la caché a `wwenglish01-v64`. El paquete no sustituye `docs/firebase-config.json` ni `firestore.rules`. Haz una exportación de progreso antes de actualizar. El HTML autónomo se ofrece por separado.

## Qué cambia
- Diagnóstico de los exámenes general, específico, final de nivel de ruta, de fascículo y acumulativo, incluyendo el informe provisional de bloque y los diez exámenes del historial.
- Aciertos, errores, omisiones, variantes aceptadas (subconjunto de aciertos), rendimiento por destreza y, si hay datos, por tipo de pregunta, nivel y tema gramatical. Prioridades de repaso orientativas; no se infieren causas psicolingüísticas a partir de una respuesta.
- Mínimos originales visibles, déficit de aciertos por requisito y aviso de tiempo agotado. Las condiciones de superación, calificación y promoción no cambian. Se corrige una indicación antigua de 18/25 en el texto para que coincida con los 20/25 del código de nivel.
- Filtros de revisión por estado y destreza. Para las preguntas nuevas se registra la categoría, tipo y fascículo, y para errores, omisiones y variantes aceptadas se conserva, cuando existe, el texto, la transcripción y la explicación de ficha. Se limita cada contexto a 1.800 caracteres, explicación a 900 y el conjunto textual adicional a 24.000 caracteres por examen. Se conservan datos adicionales principalmente en los diez informes recientes; no se borran las respuestas ni puntuaciones antiguas. Los registros previos incompletos no se recalifican ni se inventan sus datos.
- No se introduce aún el repaso adaptativo ni la evaluación de expresión oral o redacción libre.

## Pruebas y límites
`node tests/diagnostics64.test.cjs` ejecuta 17 casos aislados del módulo real con dependencias de evaluación simuladas; no equivale a una prueba de integración. Los tres scripts del HTML descomprimido pasan la comprobación de sintaxis de Node. Se comprobó que el HTML base solo cambia por el módulo, CSS, identificación de versión y dos textos informativos. El entorno de Chromium bloqueó el acceso al archivo (ERR_BLOCKED_BY_ADMINISTRATOR), por lo que queda pendiente la prueba de interfaz completa, la persistencia real, la integración con exámenes y Firebase y las instalaciones físicas. Véase `src/validation64.json`.

## Reconstrucción
`bash build.sh`, o desde el HTML compacto original V63: `python3 src/build64.py /ruta/WortWald_English_63_COMPACTO.html`; copia el resultado a `docs/index.html`. El script de navegador es `tests/validate64.py` (requiere Playwright/Chromium y acceso autorizado al archivo).
