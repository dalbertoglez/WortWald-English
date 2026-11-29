# WortWald English 57 — Fair Assessment Edition

Actualización de la V56. Su objetivo es mejorar la justicia de la corrección y la asignación de preguntas, **sin modificar las reglas de promoción ni la exigencia de la ruta**.

## Publicación

1. Haz una copia de seguridad de tu progreso y del repositorio.
2. Si ya tienes V56, descomprime el ZIP `WortWald_English_57_PWA_SOLO_CAMBIOS.zip` sobre la raíz de tu repositorio, conservando las rutas. Sobrescribe los archivos modificados.
3. Publica el cambio en GitHub Pages (carpeta `docs`). El service worker usa la caché `wwenglish01-v57`. Cierra y vuelve a abrir la PWA con conexión para recibir la actualización; si el navegador conserva la V56, refresca la página.
4. No borres los datos del sitio ni reinstales la PWA para actualizar. `docs/firebase-config.json`, las reglas de Firestore, los iconos y el identificador de instalación no han cambiado; no se incluyen en el diferencial.

## Motor de corrección

El nuevo comparador `src/assessment57.js` diferencia la respuesta literal, la puntuación accesoria, las variantes ortográficas británicas/estadounidenses, las contracciones inequívocas y las traducciones alternativas registradas para un significado concreto. No usa IA en línea, equivalencia semántica indiscriminada ni distancia ortográfica para regalar aciertos. Sigue siendo binario: cada pregunta válida suma un punto, no se conceden medios puntos. Las instrucciones explícitas de ortografía, registro, grafía, mayúsculas o forma verbal se respetan.

Los dictados admiten diferencias editoriales que no alteran las palabras: mayúsculas ordinarias, punto final, ciertos signos finales, comas introductorias claramente accesorias, comillas equivalentes y colon introductorio de una cita. Los dictados conservan las palabras escuchadas; no se cambian por sinónimos ni se desarrolla una contracción que no se oyó. No se eliminan indiscriminadamente apóstrofos, comas significativas, signos numéricos ni negaciones. Las grafías regionales inequívocas de una misma palabra se admiten salvo consigna explícita.

Las traducciones admiten variantes revisadas en pares ligados al enunciado español, además de las equivalencias léxicas por sentido de las versiones anteriores. Las preguntas abiertas de entrada literal se reformulan como traducción cuando procede. Se contextualizan glosas ambiguas, por ejemplo `dub` (doblar una película) y `fold` (plegar ropa o papel). Para el muestreo de nivel se excluyen ciertas traducciones abiertas que comparten glosa española sin una equivalencia o contexto resuelto. Las alternativas válidas identificadas se eliminan de los distractores de las preguntas aplicables.

### Regresión del examen aportado

| Respuesta del estudiante | Referencia | V57 |
|---|---|---|
| `Lucas reads: "Let".` | `Lucas reads “let”.` | Correcta: puntuación/tipografía |
| `Saucepan.` | `saucepan` | Correcta: punto final |
| `no.` | `nope` | Correcta si no se exige registro coloquial |
| `Head's carve.` | `headscarf` | Incorrecta: palabras distintas |
| `I have not understood your name.` | `I didn't catch your name.` | Correcta como traducción; se conserva la referencia idiomática |
| `gas detector` | `smoke alarm` | Incorrecta: significado distinto |

Con las restantes catorce respuestas correctas, la corrección contrafactual de ese examen sería 18/20. Esto no recalcula un examen ya entregado ni concede una promoción. Para avanzar en el examen general deben cumplirse también los mínimos por destreza. Se conservan las notas y el historial de exámenes entregados. Los bloques ya entregados dentro de un examen general pendiente se mantienen cuando coinciden con las respuestas previamente guardadas; las preguntas de intentos pendientes no se sustituyen.

## Asignación de preguntas

- Examen general: 20 preguntas por bloque, cinco por cada una de las cuatro destrezas existentes.
- Examen específico: 100 preguntas, 25 por destreza; 88 del nivel objetivo y 12 de niveles anteriores (A1: 100 A1).
- Examen final de ruta: 100 preguntas de su nivel, 25 por destreza.
- Fascículo y acumulativo: 60 preguntas, 12 por área, conservando el intervalo original.

En las pruebas de nivel, el muestreo clasifica según evidencia real: la lectura exige un texto y opciones de comprensión; las ordenaciones sin texto no cuentan como comprensión lectora; la escucha exige audio y prioriza un reparto de comprensión contextual, dictado y reconocimiento; los emparejamientos de varias palabras se retiran de las pruebas de nivel para evitar que una sola puntuación represente varias respuestas. Se mantiene la práctica de estos formatos fuera de las pruebas de nivel. Las cuotas internas de formatos son objetivos de variedad, con sustitución por formatos válidos de la misma destreza si el banco no cubre alguna subcuota.

Se selecciona desde fascículos diferentes y se evita repetir la misma evidencia o palabra siempre que el banco lo permita. A1 prioriza un conjunto manual de léxico cotidiano y excluye objetivos complementarios (saucepan, headscarf, velvet, smoke alarm, nope, etc.), construcciones como los modales perfectos, ciertos textos excesivamente largos y plantillas metalingüísticas repetitivas. A2 también filtra estructuras claramente superiores; en todos los niveles se descartan etiquetas gramaticales que superen el nivel del fascículo y defectos estructurales. Las preguntas y textos originales se conservan para una auditoría posterior y los contenidos complementarios siguen disponibles en las actividades y controles de su fascículo.

Estas restricciones son heurísticas de selección, no una validación oficial de los niveles MCER. El próximo paso es la revisión manual de naturalidad, dificultad, alternativas y progresión A1–A2, y posteriormente B1–C2.

## Notas y promoción

Se añade una valoración informativa: menos del 60 % = `Insuficiente`; desde el 60 % sin alcanzar el requisito de superación = `Aprobado sin promoción`; si se cumple el requisito = `Requisito de superación alcanzado`. Este 60 % es una decisión provisional de presentación, no un nuevo umbral de desbloqueo. En el examen general se valora el último bloque evaluado, no el promedio de los bloques anteriores. El informe muestra el motivo de aceptar una variante y la respuesta de referencia.

Las funciones `en13Pass`, `en21LevelExcellent`, `en15Promotion`, `en20Rule`, `en21LevelReady` y `en21DiagnosticCanPlace` no se modifican. General: 18/20 y 4/5 en cada destreza. Final y específico: 90/100, 90 % del bloque objetivo y 20/25 por destreza. La promoción real mantiene las condiciones de la ruta; el específico independiente no reemplaza el final. Fascículo y acumulativo: reglas originales 54/60 o 55/60 según nivel y mínimos de 9/12 o 10/12 según modalidad y nivel. Se mantienen los temporizadores y las dos escuchas por pregunta.

## Auditoría y pruebas

- `src/audit57.json`: recorrido estructural de los datos EN (326 fascículos, 480 fichas gramaticales, 23.960 entradas léxicas por fascículo y 46.216 objetos explícitos de pregunta). Los 1.294 significados españoles con múltiples formas inglesas y las plantillas señaladas son candidatos a revisión, no errores confirmados. Hay también preguntas creadas dinámicamente, que se someten a los filtros de ejecución.
- `tests/assessment57_cases.json`: regresiones positivas y negativas, incluidas las seis respuestas aportadas.
- `tests/validate57.py`: prueba del compacto en Chromium mediante Playwright. Usa almacenamiento simulado y no verifica Firebase, HTTPS, audio real ni el funcionamiento del service worker en un dispositivo real.
- `src/validation57.json`: resultados de las pruebas realizadas.
- Construcción: `bash build.sh` con Python 3; `python3 src/audit57.py` regenera el informe. La carga EN de V56 no se ha modificado.

Antes de la comercialización, verificar con usuarios reales, móviles y ordenadores, publicar la PWA en HTTPS y comprobar la sincronización de Firebase. El examen no mide expresión oral libre ni redacción abierta, y su nota no equivale por sí misma a una certificación MCER.
