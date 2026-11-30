# WortWald English 71 — Definitive Alpha Edition

## Actualización desde V69
1. Exporta una copia JSON de tu progreso y, si usas Google, comprueba el guardado en la nube.
2. Prueba el HTML compacto de V71 con un perfil de prueba. El HTML autónomo y la PWA publicada pueden usar almacenamientos separados.
3. Descomprime `WortWald_English_71_PWA_SOLO_CAMBIOS_DESDE_69.zip` en la raíz del repositorio V69 y sustituye los archivos correspondientes. No borres otros archivos. Se incluyen V70 y V71.
4. Publica los cambios; abre con Internet para activar el nuevo service worker. Verifica la versión y los avances antes de seguir estudiando. No borres datos del sitio para forzar una actualización.
5. No sustituyas tu configuración real de Firebase: el diferencial no incluye `docs/firebase-config.json`, `firebase.json`, `firestore.rules` ni índices. No hace falta desplegar reglas nuevas.

## Cambios
- 32 consignas gramaticales corregidas, conservando el índice de cada pregunta, sus respuestas y distractores. 385 grupos con mismo enunciado y respuestas distintas permanecen; en la comparación, ninguna respuesta correcta de una variante aparece como distractor de otra variante del mismo grupo. No es una certificación lingüística exhaustiva.
- 7.294 apariciones curriculares y 7.369 registros de membresía temática del diccionario enriquecidos (asociaciones, no palabras únicas). Se conserva el tema de origen. Se mantienen los enlaces contextuales entre niveles útiles para la enseñanza; no se ha reasignado el currículo indiscriminadamente.
- 26 ejemplos curriculares de más de 45 palabras simplificados y sus equivalentes de diccionario actualizados. Se conserva el 100 % de cobertura de ejemplos (23.960 apariciones, 18.271 registros de diccionario). Literaria, juegos, cultura, contexto, aleatorización, promoción y diseño conservados.
- Progreso: se elevan los límites antiguos de dominio, vocabulario introducido y favoritos; se aceptan los identificadores históricos `wwXX-lex-*` y `wwXX-sense-*`, además de los `wN`. La deduplicación de seis alias canónicos se conserva. Portfolio sin el límite antiguo de 180, con validación de fascículo y longitud de texto. Se conserva el esquema 14 y los nombres de las claves.
- Antes de adoptar progreso remoto se comprueba que la memoria coincida con el disco; se realiza una copia local previa cuando hay datos existentes, y se revierte la operación si falla. Una cuenta nueva con solo favoritos, tarjetas u otros logros ya no se considera vacía. Si falla una importación local se conserva también la vista previa existente. Los guardados idénticos no reescriben el disco.
- Sincronización: caché de serialización invalidada ante cambios de progreso o preferencias, con salida JSON idéntica. Service worker: una respuesta online válida no espera a abrir o escribir la caché; la operación de caché permanece protegida con `waitUntil`. Conserva estrategia network-first, fallback offline y exclusión de datos privados.

## Compilación y pruebas
`bash build.sh /ruta/WortWald_English_70_COMPACTO.html` reconstruye la V71 a partir de V70. El proyecto conserva los scripts de V70 y anteriores. Para pruebas de funciones que leen el HTML sin comprimir, ejecutar primero el build. Los informes están en `src/audit71.json`, `src/validation71_*.json`, `src/performance71.json` y `AUDITORIA_TECNICA_V71.md`.

## Límites de la alfa
Las pruebas controladas no equivalen a sincronización con cuentas Google reales, instalación/actualización en dispositivos físicos, revisión lingüística de cada ejercicio, auditoría de accesibilidad ni autorización de derechos de las ediciones literarias. La medición de serialización no mide la velocidad global de arranque. La prueba Chromium utiliza almacenamiento simulado y sin red. Los dos riesgos de las reglas Firestore descritos en V66 continúan pendientes de una validación de servidor/emulador; no se han cambiado las reglas sin esa validación. Se recomienda probar la conservación del progreso antes de publicar y guardar una copia externa.
