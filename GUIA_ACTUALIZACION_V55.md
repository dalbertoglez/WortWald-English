# WortWald English 55 — Soft Ruby

## Alcance
- Barra superior de ejercicios: degradado rubí pastel (#f9edf1, #f0d7e1, #e6bdcd), texto burdeos (#59162f), botones claros y progreso rubí oscuro. No se altera la disposición ni el comportamiento de V54.
- Literary English conserva las 30 obras, 129 fragmentos y 409 preguntas de V54. El ZIP de libros nuevos no se recibió en este turno; no se han inventado ni añadido fragmentos. `src/audit55.json` contiene la auditoría estructural y `src/audit55.py` permite repetirla.
- No se cambia el modelo de progreso, la configuración Firebase, las reglas Firestore de sesión única ni los identificadores de instalación PWA.

## Publicación incremental desde V54
1. Haz una copia o commit de tu repositorio V54. Descomprime el ZIP SOLO_CAMBIOS en la raíz y conserva las rutas.
2. Sustituye `docs/index.html`, `docs/sw.js` y `docs/manifest.webmanifest`. Los demás archivos nuevos o actualizados del ZIP son fuentes, guía y resultados de auditoría; si mantienes el repositorio completo, cópialos también.
3. No reemplaces tu `docs/firebase-config.json`. Las reglas Firestore son las mismas que V54: si todavía no publicaste las reglas V54, sigue `GUIA_ACTUALIZACION_V54.md`.
4. Commit y push en la rama publicada por GitHub Pages. Abre la PWA con conexión y vuelve a abrirla tras actualizar. El service worker usa `wwenglish01-v55` y conserva el ID de instalación. No borres datos del sitio para forzar la actualización: podrías perder progreso local no sincronizado.
5. Comprueba en un perfil de prueba: progreso anterior, un ejercicio, una partida, una lectura y la sesión Google en dos dispositivos. No se debe requerir una nueva instalación.

## Auditoría y pruebas
- Se verificó que el HTML descomprimido V55 difiere del V54 exclusivamente por los textos de versión, el identificador de versión y el bloque de estilos nuevo. Los tres scripts embebidos pasan `node --check`.
- Contraste calculado (WCAG fórmula de luminancia): texto de contador 7,92:1 frente al extremo más oscuro del fondo; botones 11,52:1; texto secundario 6,24:1; barra de progreso 7,08:1. Son pares de colores definidos, no una certificación de toda la aplicación.
- Auditoría estructural: no se detectaron IDs de fragmentos repetidos, textos ni enunciados idénticos tras normalización, referencias huérfanas ni preguntas con estructura inválida. Las 30 obras tienen URL registrada, pero no se verificó la correspondencia externa con la edición ni los derechos de cada fuente.
- Arranque real en navegador no verificado: navegación a archivo local bloqueada y la carga alternativa con almacenamiento simulado agotó el tiempo de prueba. No se probaron Firebase, instalación real, Safari ni dispositivos físicos.

## Próximas prioridades
1. Incorporar el ZIP de clásicos con trazabilidad de obra, autor, edición, localización, derechos y revisión pedagógica de cada pregunta. Diversificar: Alice y Dorian concentran 101/129 fragmentos; las otras 28 obras tienen uno cada una.
2. Pruebas de regresión de ruta, reanudación, repaso, exámenes, puntuación, vidas y juegos; revisar que las respuestas correctas aparecen en posiciones variadas en todas las rutas de interfaz.
3. Integración Firebase con dos dispositivos reales, conflictos, desconexión, recuperación, reglas y restauración de copias; validar que no se filtra progreso entre perfiles.
4. Accesibilidad móvil y escritorio, lectores de pantalla, teclado, zoom, contraste y ausencia de superposiciones; pruebas Safari/iOS, Android y Windows.
5. Medir carga, caché y almacenamiento en móviles modestos. Plantear modularización del HTML monolítico y bancos de datos con migraciones y pruebas.
6. Piloto de usuarios, evaluación didáctica por nivel, privacidad, derechos de contenidos e indicadores de aprendizaje antes de publicación comercial.
