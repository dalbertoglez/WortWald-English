# WortWald English 70 — Literary & Thematic Review Edition

## Actualización
- Desde V65: utilizar exclusivamente `WortWald_English_70_PWA_SOLO_CAMBIOS_DESDE_65.zip`.
- Desde V69: utilizar exclusivamente `WortWald_English_70_PWA_SOLO_CAMBIOS_DESDE_69.zip`.
- Exportar previamente una copia del progreso y probar el HTML compacto. Descomprimir el ZIP diferencial en la raíz del repositorio, sustituyendo los archivos correspondientes. No borrar archivos ajenos al ZIP ni modificar la configuración de Firebase. Publicar los cambios y probar la actualización de la PWA.

## Cambios
- Literary English: 35 obras, 294 fragmentos, 956 preguntas; +48 fragmentos y +208 preguntas (180 sobre los fragmentos nuevos y 28 sobre los anteriores). Cuatro opciones y explicación por pregunta nueva. Los pasajes proceden de 12 PDF aportados previamente; se conserva la referencia de página. Los PDF completos no se redistribuyen. La comprobación de derechos de las ediciones para publicación comercial sigue pendiente.
- Las 208 preguntas nuevas son voluntarias, no se incorporan al currículo obligatorio. Se excluyen 29 pasajes antiguos (79 preguntas) de la generación de microlecciones por asociación temática deficiente; se mantienen en el catálogo Literary English con sus claves de acceso anteriores. No se introduce repetición espaciada ni se cambia el sistema de consolidación, promoción, corrección o aleatorización. Juegos y estilos intactos.
- Diccionario general: 231 registros completados; 18.271/18.271 con pareja bilingüe. Los 23.960 ejemplos curriculares se conservan completos.
- Auditoría de 326 fascículos, 480 fichas gramaticales, 562 notas de contexto, 326 notas culturales y 69 itinerarios especializados. No se detectaron enlaces inválidos en las relaciones comprobadas. Los metadatos de origen divergentes (7.167), enlaces entre niveles (466), grupos de enunciado coincidente con respuestas distintas (387) y ejemplos de más de 45 palabras (26) son candidatos a revisión, no errores confirmados. C2 tiene 166 preguntas gramaticales estáticas para 71 fichas; no es una medida de todas las actividades generadas.

## Validación
- 14/14 comprobaciones estructurales y de sintaxis; 8/8 pruebas unitarias de alcance literario.
- Chromium en memoria: agotó el tiempo de inicialización (12 s); prueba integrada pendiente. Sin validación física de PWA ni Firebase real. No se certifica exhaustivamente el nivel MCER, la calidad de cada frase ni los derechos de cada edición.
- Informe: `src/audit70.json`; pruebas: `src/validation70_structure.json`, `src/validation70_scope.json`, `src/validation70_browser.json`.
- Reconstrucción desde V69: `bash build.sh /ruta/WortWald_English_69_COMPACTO.html`. Los pasajes y preguntas están en `src/literary70_*.tsv/json`; no se requieren los PDF para compilar.
