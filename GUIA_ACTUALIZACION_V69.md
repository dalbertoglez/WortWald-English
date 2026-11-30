# WortWald English 69 — Vocabulary Completion Edition

## Actualización acumulativa desde V65

1. Exporta una copia del progreso desde WortWald antes de publicar.
2. Descomprime `WortWald_English_69_PWA_SOLO_CAMBIOS_DESDE_65.zip` en la raíz del repositorio de GitHub, respetando las carpetas y sustituyendo los archivos correspondientes. No borres los restantes.
3. Confirma los cambios en GitHub y espera a que GitHub Pages publique la nueva edición. Abre WortWald con conexión a Internet para que el service worker v69 actualice su caché. Si la edición anterior permanece visible, cierra las pestañas de WortWald y vuelve a abrir la aplicación. No borres el almacenamiento del navegador sin una copia de seguridad.
4. Comprueba el progreso, el acceso a un fascículo y al diccionario. La configuración Firebase, las reglas Firestore, la identidad de instalación y los iconos no cambian. No es necesario instalar versiones intermedias ni republicar reglas de Firebase.

## Contenido

- 23.960/23.960 apariciones léxicas curriculares con ejemplos en inglés y castellano en los campos principales de los 326 fascículos.
- A1: 3.422; A2: 4.083; B1: 4.126; B2: 4.183; C1: 4.153; C2: 3.993. Ninguna pendiente.
- Se completan las 5.852 apariciones pendientes de V68, mediante 1.098 pares redactados y asignados a palabras y acepciones concretas. Muchos pares ilustran varias entradas relacionadas. 5.792 de esas apariciones no tenían antes tampoco un ejemplo visible en los campos históricos contemplados por la auditoría.
- Diccionario general: 18.040/18.271 registros con pareja principal, 231 pendientes (fuera de la cobertura curricular completa). No se suman los registros del diccionario y los fascículos como palabras únicas.
- Se conservan las parejas anteriores y los identificadores, las notas culturales y de contexto, los juegos, Literary English, la evaluación, las reglas de promoción y la aleatorización. Solo cambia el contenido de ejemplos y la identificación de versión en el código empaquetado.

## Reconstrucción

Desde el HTML compacto de V68, ejecutar `bash build.sh /ruta/WortWald_English_68_COMPACTO.html`. El script `src/build69.py` integra las tandas `src/examples69_b1.tsv`, `src/examples69_b2.tsv`, `src/examples69_c1.tsv`, `src/examples69_c2.tsv`, genera el HTML y los registros de auditoría. Sin argumento, intenta reconstruir la cadena histórica desde fuentes anteriores; no se ha repetido esa cadena completa en esta validación.

## Comprobaciones y límites

- `tests/validate69_structure.py /ruta/WortWald_English_68_COMPACTO.html`: once comprobaciones estructurales y de sintaxis superadas, incluido el 100 % de cobertura de los seis niveles, preservación de datos y ejemplos anteriores y código y CSS idénticos salvo título.
- `tests/validate69_browser.py`: intento de arranque en Chromium en memoria, sin red y con almacenamiento simulado, agotó el tiempo de inicialización. No se considera superado. No se han probado Firebase real ni instalaciones físicas de la PWA. Conviene probar el compacto y el acceso a un fascículo antes de publicar.
- El indicador de cobertura mide existencia de dos campos de ejemplo no vacíos. Los pares se redactaron por bloques y pueden contener varias palabras relacionadas; la coincidencia automatizada del lema no certifica por sí sola la corrección del significado, traducción, naturalidad o nivel MCER. Se recomienda una revisión cualitativa adicional, especialmente de los ejemplos largos y especializados.
- Los informes `src/audit69.json`, `src/examples69_changes.tsv`, `src/examples69_pending.tsv`, `src/validation69_structure.json` y `src/validation69_browser.json` conservan la trazabilidad.
