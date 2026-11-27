# WortWald English 53 — Connected & Narrative Edition

Base: V52. La interfaz general, los 326 fascículos, el diccionario, los planes de examen, el banco general y el corpus literario se conservan. Se modifican solo los juegos narrativos, el adaptador de cuenta y el empaquetado web instalable.

## Contenido narrativo

- 12 aventuras, 48 capítulos, 8 retos principales por capítulo (384), 48 retos alternativos (432 en total).
- 96 decisiones críticas principales: una bifurcación y una decisión final por capítulo. La bifurcación equivocada inserta una escena de recuperación propia; fallar esa escena o la decisión final termina la misión. Los fallos lingüísticos mantienen las vidas y la reparación original.
- 48 finales narrativos. Los capítulos ya completados y los intentos guardados de V51/V52 se conservan; los nuevos intentos utilizan las colas ampliadas.
- Puntuación íntegra; segmentación de oraciones y pausas de 180–250 ms entre ellas. Comas, dos puntos y punto y coma quedan en la oración, para que la voz los interprete. Se conserva la voz elegida y el control de cancelación por pantalla.
- Modo de pruebas: 48 capítulos abiertos, estado temporal; no se guarda en el progreso real ni se envía al sistema remoto.

## Qué archivo utilizar

- `WortWald_English_53_COMPACTO.html`: edición autónoma para probar en el navegador; no permite iniciar sesión con Google por `file://`.
- `WortWald_English_53_GITHUB_PWA.zip`: paquete de repositorio, con `docs/index.html`, manifiesto, iconos, service worker, adaptador Firebase, reglas, pruebas y fuentes reproducibles.
- `WortWald_English_53_FUENTES_EDITABLES.zip`: código y contenidos, auditoría y prueba de navegador, HTML completo y compacto, configuración del repositorio.
- `windows/Abrir_WortWald.cmd`: lanzador opcional para Windows que usa la asociación HTTPS del sistema (el navegador predeterminado). No es un EXE/MSI. La PWA se instala desde el navegador que se prefiera si este admite instalaciones.

No se ha compilado un APK ni un instalador EXE/MSI firmado. Una PWA es el formato instalable elegido para conservar exactamente la misma interfaz web y evitar un navegador incrustado. Requiere publicar mediante HTTPS, excepto para una prueba local. La instalación física y el inicio de sesión real no se han probado aquí.

## Construcción reproducible

En el repositorio, ejecutar `bash build.sh` (Python 3). La compilación utiliza `src/base52.html.gz`, `branches53.tsv`, `outcomes53.tsv`, `version53.js`, `cloud53.js`, `style53.css`, `compact_template.html` y `build53.py`. No se necesita la red para generar el HTML. El comando actualiza `docs/index.html`, pero no toca la configuración Firebase. El HTML autónomo y el de `docs` son el mismo código comprimido.

## Guardado remoto

Con Google habilitado en el proyecto, la cuenta se asocia a un perfil local mediante SHA-256 de proyecto y UID. La sesión Firebase se mantiene en el navegador. El botón «Continuar con Google» utiliza el SDK web; no pide ni almacena contraseñas de Gmail. Invitado y perfiles locales siguen disponibles. El límite previo de cinco perfiles en el navegador se conserva (incluidas las vinculaciones locales a Google); el invitado no cuenta. Un perfil Google ya vinculado se selecciona mediante la cuenta autenticada.

El progreso se guarda localmente con el motor habitual. Una cuenta conectada envía una copia comprimida del progreso y las preferencias seis segundos después de los cambios; también comprueba cambios cada 30 segundos y cuando vuelve la conexión. Hay un botón «Guardar ahora». No se garantiza que una petición asíncrona termine si el sistema cierra la aplicación abruptamente; el progreso local es la primera copia. Los cambios no enviados se reintentan al reabrir el perfil y recuperar la conexión.

Firestore usa `users/{uid}/wortwald/snapshot` y `users/{uid}/wortwald/snapshot/chunks/{0..23}`. La cabecera tiene revisión, número de fragmentos, SHA-256, fecha del servidor y formato. Los fragmentos (máximo 240.000 caracteres base64 por documento; 24 por copia) contienen el JSON comprimido, sin el diccionario ni el banco de preguntas. La escritura de cabecera y fragmentos es atómica mediante una transacción. Los límites de tamaño y el digest protegen la integridad del formato. SHA-256 no cifra los datos ni sustituye las reglas de seguridad.

Una cuenta nueva sin avance local puede restaurar una copia de nube. Si el mismo perfil tiene versiones distintas, se detiene el guardado y se pueden descargar ambas copias. Solo una decisión explícita permite sustituir una de ellas; no hay una fusión granular automática. Si otro dispositivo guarda durante la decisión, la operación se rechaza. Usa una única sesión activa por cuenta en esta primera edición. La configuración de voz u otras preferencias locales puede depender del dispositivo. No subir certificados, contraseñas, archivos de credenciales privadas ni copias reales del progreso al repositorio.

Las reglas de Firestore proporcionadas están diseñadas para permitir solamente al UID autenticado por Google leer y escribir su propia copia, con validación de forma y revisión. No son un sistema antifraude de exámenes: el progreso se calcula en el cliente y el propio usuario puede modificar sus datos. No hay panel de administración ni borrado automatizado de cuenta y datos remotos. Antes de abrir al público, verificar reglas con emulador y probar dos cuentas reales; añadir privacidad, eliminación de datos y recuperación de incidencias.

El archivo `docs/firebase-config.json` está desactivado (`enabled: false`) hasta que el propietario configure el proyecto. No se ha conectado ninguna base real. La prueba de navegador usa almacenamiento, voz y Firestore simulados; las pruebas de reglas con el emulador se incluyen, pero no se han ejecutado aquí. La navegación a HTTPS se bloqueó en el entorno, por lo que tampoco se ha probado la instalación física PWA ni el flujo OAuth real.

## Configuración e instalación

Consultar `GUIA_FIREBASE_PWA53.md` (incluida en el repositorio) para instrucciones exactas y pruebas previas a activar usuarios.
