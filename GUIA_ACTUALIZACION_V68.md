# WortWald English 68 — Vocabulary Completion Edition

## Actualización acumulativa V65 → V68
Descomprimir el ZIP diferencial y sustituir los archivos en las rutas correspondientes. No es necesario instalar las versiones 66 ni 67 por separado. Conservar la configuración Firebase. Exportar una copia del progreso y probar el HTML compacto antes de publicar, porque la prueba integrada de navegador no terminó correctamente. Abrir la PWA con conexión para recibir la nueva caché v68.

## Cobertura de los campos principales de los fascículos
| Nivel | Total | Cubiertas V67 | Cubiertas V68 | Pendientes V68 |
|---|---:|---:|---:|---:|
| A1 | 3422 | 3422 | 3422 | 0 |
| A2 | 4083 | 2643 | 4083 | 0 |
| B1 | 4126 | 2246 | 2955 | 1171 |
| B2 | 4183 | 2486 | 2753 | 1430 |
| C1 | 4153 | 2263 | 2416 | 1737 |
| C2 | 3993 | 2351 | 2479 | 1514 |
| Total | 23960 | 15411 | 18108 | 5852 |

530 pares bilingües redactados y utilizados (varias entradas pueden compartir un ejemplo temático); 2697 apariciones enriquecidas en fascículos. Diccionario: 12286/18271 frente a 9786 en V67. Se conservan las parejas anteriores. La cobertura mide presencia de campos, no calidad individual certificada. La asignación directa parte del fascículo y término, con transferencia por lema, glosa completa y categoría coincidentes; algunas frases agrupadas pueden exigir más de un término y ser más largas de lo deseable para A2. Los registros de cambios y pendientes están en src/.

## Validación
11/11 comprobaciones estructurales y de sintaxis superadas: código idéntico salvo título, datos ajenos a ejemplos intactos, cobertura A1 y A2, preservación de parejas anteriores e identidad de registros. Chromium: tiempo agotado esperando inicialización de la aplicación (12 s); no se considera validación de navegador superada. No se han probado Firebase real ni instalación física. No se modifican reglas de promoción, aleatorización, interfaz, configuración ni reglas de Firebase. El service worker cambia únicamente la versión de caché respecto a V67.

Reconstrucción de esta edición desde V67: `bash build.sh /ruta/WortWald_English_67_COMPACTO.html`. La cadena histórica completa no se ha repetido.
