# WortWald English 54 · Ruby Edition

## Actualización desde V53

1. Haz una copia de tu repositorio y exporta el progreso de las cuentas importantes. Sincroniza los dispositivos antes del cambio.
2. Sustituye `docs/index.html`, `docs/sw.js` y `docs/manifest.webmanifest` por los archivos nuevos, conservando la estructura. No modifiques `docs/firebase-config.json`: el ZIP diferencial no lo contiene. Si usas el ZIP completo en un repositorio ya configurado, conserva tu archivo Firebase existente.
3. Publica también `firestore.rules` desde Firebase Console → Firestore Database → Rules, o desde la raíz de tu repositorio con `firebase deploy --only firestore:rules --project TU_PROYECTO`. No borres las colecciones existentes. Coordina la publicación de las reglas y de la PWA: V53 ya no podrá guardar con las reglas V54.
4. Publica los cambios en GitHub Pages; abre la PWA con conexión y recarga para que se instale el service worker v54. Si sigue apareciendo V53, cierra las pestañas de WortWald y vuelve a abrir. No borres datos de sitio ni desinstales como primer recurso, porque podrías perder avances locales no sincronizados.

## Sesión conectada única

- El documento `users/{uid}/wortwald/session` contiene un identificador aleatorio de sesión, `authTime`, estado activo y fecha de servidor. El último inicio explícito de sesión en Google sustituye al anterior. La aplicación escucha cambios del documento y verifica la sesión al volver a primer plano, reconectar, sincronizar y periódicamente. Si detecta una sesión sustituida, se desconecta de Firebase, vuelve al perfil invitado y conserva el progreso local del perfil anterior. El perfil Google necesita autenticarse nuevamente para volver a abrirse.
- Una sesión de V53 que se restaura por primera vez puede crear el documento si todavía no existe; no puede sustituir una sesión ya existente sin un inicio explícito. Las nuevas escrituras incluyen el identificador de sesión y lo comprueban dentro de la transacción; las reglas también comprueban el tiempo de autenticación. El formato anterior de las copias sigue siendo legible por el dispositivo autorizado.
- La restricción es para cuentas Google conectadas mediante esta aplicación. Invitado y perfiles locales siguen disponibles. Sin conexión no existe revocación instantánea; se verifica al recuperar la red. Una pestaña en segundo plano puede tardar en recibir el aviso. Los cambios locales no sincronizados no se borran ni se fusionan automáticamente. La sincronización sigue usando detección de conflictos y copias exportables de V53.
- Este mecanismo no equivale a revocar todos los tokens de Google/Firebase ni identifica físicamente el hardware. `auth_time` tiene precisión de segundos: dos autenticaciones en el mismo segundo pueden compartir permiso de lectura hasta la desconexión del cliente anterior, aunque la aplicación y las escrituras normales verifican también el identificador de sesión. Para garantías estrictas contra clientes modificados sería necesario un servidor de confianza con credenciales de sesión propias y autorización por dispositivo.

## Prueba de aceptación recomendada

1. En un ordenador, entra con Google y pulsa Guardar ahora. Comprueba que se guarda.
2. En un móvil, entra con la misma cuenta. Verifica que el ordenador vuelve al invitado y que se mantiene su copia local.
3. Inicia sesión expresamente en el ordenador: el móvil debe cerrar su sesión. Repite con un dispositivo offline y reconéctalo.
4. Prueba que otra cuenta Google no se ve afectada; prueba también un perfil local y el invitado.
5. Comprueba los conflictos si un dispositivo tenía cambios aún no enviados.
6. Desde Configuración, abre la sección final Herramientas avanzadas y activa/desactiva el modo de pruebas. Abre aventuras y Literary English. Verifica que no se guardan los resultados de prueba.

## Validación

Se realizó una prueba de Chromium móvil (390×844) de la primera compilación V54 con almacenamiento simulado, sin errores JavaScript: inicio, 409 preguntas literarias, 30 obras, aventura de ocho retos, barra rubí, pie de controles estático, respuesta correcta y predicado de sesión. La navegación a localhost fue bloqueada por el entorno; el intento posterior de volver a ejecutar la prueba completa no terminó. La compilación final se comprobó mediante sintaxis JavaScript y descompresión íntegra. No se ha ejecutado el emulador de Firestore ni una autenticación real con Google. El ZIP incluye pruebas para el emulador (`npm install`, `npx firebase emulators:exec --only firestore --project demo-wortwald "npm run test:rules"`). Los archivos de configuración Firebase de ejemplo siguen deshabilitados, como en la V53 recibida.
