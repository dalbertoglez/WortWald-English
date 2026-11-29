# WortWald English 63 — English in Context

## Actualización desde V62

Utiliza `WortWald_English_63_PWA_SOLO_CAMBIOS_DESDE_62.zip`. Descomprime en la raíz del repositorio V62 respetando rutas, sustituye los archivos y confirma los cambios en GitHub. No hay archivos que borrar. No se modifica `docs/firebase-config.json`, ni las reglas de Firestore, ni las condiciones de promoción. Abre la PWA con conexión para renovar la caché (`wwenglish01-v63`). Si tu repositorio no está en V62, actualiza primero a V62 o utiliza el proyecto completo preservando tu configuración Firebase y las reglas publicadas. El HTML autónomo es independiente de la instalación PWA.

## Cambios

- 562 notas examinadas estructuralmente y lector unificado con el diseño Soft Ruby de Cultura, tanto en biblioteca como en lección.
- 317 títulos temáticos traducidos al castellano. El filtro por edición histórica desaparece de Comunicación; se mantienen búsqueda bilingüe, nivel, situación y fascículo.
- 78 diálogos originales (156 expresiones), con audio mediante el motor de voz existente, traducciones ocultables y claves de uso; 78 ejercicios nuevos de respuesta contextual con explicación.
- Se eliminan 526 párrafos de plantilla de 263 notas. 2.630 apariciones de fórmulas de aclaración y sus 5.260 preguntas se conservan en desplegables; se excluyen de la nueva generación basada en las notas cuando hay al menos tres alternativas sustantivas. No se reescriben colas ya guardadas. Se conservan las preguntas antiguas y su posición en cada nota.
- 7.206 apariciones de expresiones y 10.408 preguntas en total. Las 113 notas de registro coloquial sin autoevaluación siguen como material de consulta.
- Cultura mantiene sus 326 artículos y datos íntegros; se elimina la capa de filtrado geográfico antigua «País o región» y se mantiene «Territorio», junto con el atlas internacional.

## Verificación y límites

La auditoría y los resultados de Chromium se incluyen en `src/audit63.json`, `src/validation63.json`, `src/validation63_exams.json` y `src/validation63_static.json`. La revisión lingüística es selectiva, no una revisión manual de todas las expresiones ni una certificación MCER. El audio depende de las voces disponibles en cada dispositivo. No se ha probado la sesión de Firebase con cuentas reales ni la instalación física de la PWA. El sistema de promoción no ha sido editado.

## Reconstrucción

`bash build.sh` ejecuta la cadena de compilación hasta V63. Para reconstruir sobre una copia exacta del HTML compacto V62, también se puede ejecutar `python3 src/build63.py /ruta/al/WortWald_English_62_COMPACTO.html` y copiar el resultado a `docs/index.html`. Las pruebas de navegador requieren Python, Playwright y Chromium (`tests/validate63.py`, `tests/validate63_exams.py`).
