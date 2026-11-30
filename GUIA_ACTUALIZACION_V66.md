# WortWald English 66 — Vocabulary & Reliability Edition

## Actualización
1. Exporta una copia de tu progreso antes de instalar. Prueba el HTML compacto primero.
2. Si instalaste V65, utiliza `WortWald_English_66_PWA_SOLO_CAMBIOS_DESDE_65.zip`. Si tu repositorio sigue en V63, usa `WortWald_English_66_PWA_SOLO_CAMBIOS_DESDE_63.zip`. No instales ambos.
3. Descomprime en la raíz del repositorio, sustituyendo los archivos correspondientes. Conserva los demás archivos y tu configuración de Firebase.
4. Confirma los cambios en GitHub. Abre WortWald conectado a Internet. Si sigue apareciendo la versión anterior, cierra las pestañas de WortWald y vuelve a abrirlo. No borres almacenamiento local ni datos de usuario.

## Cambios
- 326 fascículos, 23.960 apariciones léxicas. Se añadieron o recuperaron ejemplos bilingües en 6.969 apariciones (3.585 recuperaciones de archivos, 2.733 usos de frases redactadas, 585 de pares del curso, 66 de entradas de igual acepción). Se prepararon 664 pares nuevos, de los que se utilizaron 624. La cobertura de campos principales pasó de 4.703 a 11.672; considerando también los campos históricos consultables, de 8.396 a 11.752. Los conteos de diccionario son independientes: 3.895 registros enriquecidos, 1.599 con cobertura antes inexistente según los campos examinados. No son palabras únicas adicionales. Los pares se vinculan mediante coincidencias de lema y sentido, con revisión selectiva; requieren control lingüístico individual.
- Correcciones de sincronización, restauración local, descodificación de copias, caché PWA y tolerancia a historial malformado. Consulta `AUDITORIA_TECNICA_V66.md`.
- Se preservan las parejas bilingües completas anteriores, identificadores, orden, datos educativos ajenos al vocabulario, lógica de evaluación, promoción, aleatorización y estilos. No se modifica la interfaz; se actualiza la identificación de versión.

## Reconstrucción y pruebas
`bash build.sh /ruta/al/WortWald_English_65_COMPACTO.html` reconstruye incrementalmente desde el HTML compacto V65. Sin argumento intenta la cadena histórica; esta no se ha repetido completa. Los archivos `src/examples66.txt`, `src/examples66_changes.tsv` y `src/examples66_pending.tsv` documentan el trabajo y lo pendiente. Las pruebas nuevas están en `tests/technical66.test.cjs`, `tests/validate66_structure.py` y `tests/validate66_browser.py`. Consultar los informes JSON de validación. Las pruebas de navegador en memoria utilizan almacenamiento simulado y sin acceso a red; no sustituyen una instalación PWA real ni una prueba de Firebase.
