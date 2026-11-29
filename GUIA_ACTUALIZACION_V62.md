# WortWald English 62 — World Culture Edition

## Actualización desde V61

1. Haz copia del repositorio y exporta el progreso si tu instalación lo permite.
2. Descomprime `WortWald_English_62_PWA_SOLO_CAMBIOS_DESDE_61.zip` en la raíz del repositorio V61 y sustituye los archivos coincidentes respetando las carpetas. No subas el ZIP sin extraer.
3. Confirma los cambios en GitHub. Mantén GitHub Pages publicando `docs/`. La configuración Firebase, las reglas de Firestore y los iconos no se incluyen en el diferencial porque no cambian.
4. Abre WortWald con conexión a Internet. El service worker `wwenglish01-v62` actualiza la caché pública. Si persiste V61, cierra las ventanas de la PWA y vuelve a abrirla con conexión. No borres los datos locales.
5. Comprueba Cultura: filtro por territorio (por ejemplo, Gales), nivel A1, artículo A1-32, cambio de idioma y enlace de referencia; abre C2-37 y el contexto histórico desplegable.

## Cambios exclusivos de Cultura

- 326 artículos conservados; 860 secciones bilingües (814 anteriores, 46 nuevas). Se mantienen las reflexiones abiertas y todos los identificadores, enlaces relacionados y textos originales.
- 46 nuevos apuntes sobre Estados Unidos (7), Irlanda del Norte (7), Gales (7), Escocia (5), Canadá (4), Australia (4), Nueva Zelanda (4), Irlanda (3), Singapur (3) y Sudáfrica (2). Están distribuidos en A1–C2, en fascículos ya existentes. No cambian el número de fascículos ni su evaluación.
- Filtro por territorio combinable con el nivel y la búsqueda bilingüe. Etiquetas geográficas basadas en metadatos explícitos y nuevos apuntes, no en menciones incidentales. Inglaterra tiene su propio filtro, y las cuatro naciones se incluyen también en Reino Unido.
- Estilo editorial Soft Ruby común a biblioteca, dossier y lectura de sesión: cabecera, selector de idioma, tarjetas, etiquetas, secciones, enlaces, lectura en voz alta y desplegables. Se ha retirado la bandera británica de la cabecera cultural y del selector cultural del dossier.
- Las 326 notas tienen alguna referencia registrada (95 en V61). Se incorporan 268 asociaciones de referencia a artículos y 63 URL nuevas distintas. Se distingue «Apunte documentado» de «Lectura recomendada» sin mostrar estados de trabajo interno.
- Los avisos de revisión o falta de fuentes desaparecen del lector público en ambos idiomas. La procedencia se conserva en los datos y la auditoría técnica. Una lectura recomendada no certifica todas las afirmaciones del artículo, ni todas las fuentes antiguas han sido revalidadas. Algunas referencias son catálogos y guías institucionales temáticas, no citas directas de cada hecho.

## Reconstrucción y comprobaciones

`bash build.sh` reconstruye el HTML compacto desde la cadena de compilación y copia el resultado a `docs/index.html`. Para reconstruir exclusivamente V62 desde una edición V61 auténtica: `python3 src/build62.py /ruta/WortWald_English_61_COMPACTO.html` y copiar el HTML compacto generado a `docs/index.html`.

Los ficheros `src/culture62_references.tsv`, `src/culture62_regions.tsv`, `src/culture62_map.tsv`, `src/culture62_ui.js` y `src/culture62_style.css` contienen las aportaciones. `src/audit62.json` recoge el inventario de fuentes, regiones y secciones por nota. `tests/validate62.py` prueba la representación mediante Playwright y Chromium.

Pruebas: 1.956/1.956 representaciones de 326 notas en dos idiomas y tres modos; 32/32 regresiones de corrección V57; 10 filtros geográficos, filtro combinado, idioma, desplegable y ausencia de desbordamiento en móvil y escritorio; 3/3 scripts con sintaxis válida. Datos educativos fuera de Cultura idénticos a V61. Las pruebas de navegador simulan almacenamiento; no sustituyen una instalación PWA en un móvil real, verificación de Firebase real ni revisión histórica independiente de cada afirmación. Las fuentes externas requieren conexión; los artículos siguen disponibles sin conexión tras la instalación.
