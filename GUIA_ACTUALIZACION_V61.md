# WortWald English 61 — Cultural Heritage Edition

## Instalación desde V57 (GitHub Pages)

1. Haz una copia del repositorio y exporta el progreso desde la aplicación si dispones de esa opción.
2. Descomprime `WortWald_English_61_PWA_SOLO_CAMBIOS_DESDE_57.zip` en la raíz del repositorio V57, conservando las rutas; sustituye los archivos coincidentes. No subas el ZIP sin descomprimir.
3. Confirma los cambios en GitHub. Mantén GitHub Pages publicando desde `docs/`. No reemplaces tu configuración Firebase: el diferencial no incluye `docs/firebase-config.json`, ni las reglas de Firestore (idénticas a V57).
4. Abre la PWA con conexión. El service worker v61 descarga los activos y sustituye la caché pública anterior. Si continúa mostrándose V57, cierra las ventanas de la PWA y vuelve a abrirla con conexión. No borres los datos locales de la aplicación para actualizar.
5. Comprueba la versión, el progreso, el inicio de sesión y abre Cultura. Prueba A1-03 y C2-04 en ambos idiomas, abre el contexto compartido y consulta un enlace de fuente.

## Contenido V61

- 326 notas auditadas estructuralmente, 814 secciones bilingües frente a 699.
- 86 apuntes documentados con 34 URL de referencia distintas consultadas el 29/11/2026; 83 asociaciones nuevas de fuente a nota. 95 notas con fuentes frente a 27 (86 con referencias contrastadas en esta versión y 9 solo heredadas). 231 aún sin fuente registrada. El contraste se limita a hechos concretos, no certifica el resto de cada artículo.
- 29 secciones de lengua y cultura nuevas; 3 reparaciones de redacción española.
- Los 136 artículos C1 y C2 de los itinerarios especializados muestran primero su perspectiva propia. El contexto histórico común, que se mantiene íntegro salvo ajustes de traducción puntuales, queda disponible en un desplegable. Cada uno tiene una reflexión propia, opcional y sin calificación.
- Identificadores, enlaces de lecturas relacionadas y textos anteriores conservados (salvo los ajustes explícitos de traducción). Notas de contexto, bancos de ejercicios, reglas de promoción y demás contenido educativo idénticos a V60.

## Código y verificación

`bash build.sh` reconstruye el HTML autónomo y `docs/index.html`; no necesita red. `src/culture61_sources.tsv`, `culture61_practice.tsv`, `culture61_lenses.tsv` son las aportaciones editoriales. `src/audit61.json` contiene el inventario por artículo; `tests/validate61.py` comprueba la presentación mediante Playwright/Chromium. Las fuentes enlazadas requieren conexión, la lectura permanece disponible en el HTML.

Los avisos de fuentes diferencian referencias nuevas contrastadas para afirmaciones concretas, referencias antiguas aún por verificar y ausencia de fuentes. No debe interpretarse como una certificación histórica de todos los artículos, ni como asesoramiento médico, jurídico o normativo. Quedan 231 notas sin fuentes y la revisión individual del resto de afirmaciones. No se han probado cuentas Firebase reales ni la instalación física de la PWA.
