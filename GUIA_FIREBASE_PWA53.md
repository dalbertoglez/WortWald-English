# WortWald English 53 — guía de publicación e instalación

**Destino:** GitHub Pages (edición educativa de prueba), Firebase Authentication con Google y Cloud Firestore. Windows y Android usan la misma PWA; no se requiere Edge. No se utiliza Excel.

## 0. Antes de empezar

1. Exporta una copia de los avances V52 desde Progreso. El almacenamiento de un archivo local no se comparte automáticamente con el nuevo dominio HTTPS.
2. Descomprime `WortWald_English_53_GITHUB_PWA.zip`. No subas el ZIP sin descomprimir. La carpeta que contiene `docs`, `src`, `firebase.json` y `firestore.rules` es la raíz del repositorio.
3. Mantén `docs/firebase-config.json` con `enabled: false` mientras configuras la infraestructura.
4. Firebase y GitHub deben pertenecer a tu cuenta. No necesitas proporcionar contraseñas ni claves privadas a nadie.

## 1. GitHub Pages

- Crea un repositorio llamado `wortwald-english`. Puedes mantener las fuentes en privado, pero GitHub Pages para repositorios privados requiere una modalidad de cuenta compatible; si no está disponible, publica solo `docs` en un repositorio educativo público separado. Decide la licencia y revisa qué material haces público.
- Sube el contenido extraído con GitHub Desktop o `git` (no subas `node_modules`, exportaciones de estudiantes ni credenciales).
- En el repositorio: **Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save**. Activa HTTPS si está disponible.
- Espera a que GitHub indique que se ha publicado. Obtendrás una dirección del tipo `https://TU-USUARIO.github.io/wortwald-english/` (ejemplo, no una URL ya existente).
- Prueba la web sin configurar Firebase. Debe conservar la interfaz de la V52 y funcionar como invitado.
- Para desarrollo opcional en Codespaces: `Code → Codespaces → Create codespace`, y `python3 -m http.server 8000 --directory docs`; abre el puerto reenviado. Para recompilar desde las fuentes, `bash build.sh`. Si solo modificas `docs/firebase-config.json`, no hace falta recompilar.

GitHub Pages no es el alojamiento recomendado para un servicio SaaS comercial. En una explotación comercial valora Firebase Hosting u otro proveedor compatible. Los cambios de origen pueden requerir migración de progreso.

Documentación: https://docs.github.com/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages

## 2. Crear el proyecto Firebase y registrar la web

1. Abre https://console.firebase.google.com/ e inicia sesión en tu cuenta de administración.
2. Crea un proyecto (por ejemplo, WortWald English). Anota el **ID del proyecto**, que puede ser distinto del nombre visible. Google Analytics es opcional; puedes desactivarlo en el piloto.
3. Desde el resumen del proyecto o **Configuración del proyecto → General → Tus aplicaciones**, registra una aplicación **Web** (icono `</>`). Ponle un nombre como `WortWald Web`. No necesitas registrar una aplicación Android nativa ni añadir huellas SHA para esta PWA.
4. Copia el objeto `firebaseConfig` público que muestra Firebase. Los valores habituales son `apiKey`, `authDomain`, `projectId`, `storageBucket`, `messagingSenderId` y `appId`. Conserva los valores exactos. No uses una clave privada de cuenta de servicio. No pegues contraseñas ni secretos OAuth en GitHub. La configuración web identifica el proyecto, pero las reglas de seguridad controlan los datos.

## 3. Activar Google

1. En Firebase, abre **Build → Authentication → Get started / Comenzar**.
2. Ve a **Sign-in method / Método de acceso → Google → Enable**. Selecciona el correo de asistencia del proyecto y guarda.
3. En **Authentication → Settings → Authorized domains**, añade el dominio exacto de publicación, por ejemplo `TU-USUARIO.github.io`. Es un nombre de dominio, sin `https://`, sin `/wortwald-english/`. Si publicas en un dominio personalizado, añade también ese dominio. Para probar en localhost, autorízalo de manera expresa si no figura ya en la lista. No añadas dominios que no controles.
4. Conserva el `authDomain` que Firebase te ha proporcionado (habitualmente `ID-PROYECTO.firebaseapp.com`). La aplicación usa una ventana emergente de Google mediante Firebase. Si el navegador bloquea la ventana, permite ventanas emergentes para el sitio o abre la misma URL en el navegador normal e inténtalo allí.

Documentación: https://firebase.google.com/docs/auth/web/google-signin?hl=es-419

## 4. Crear Cloud Firestore y publicar reglas

1. En Firebase, entra en **Build → Firestore Database → Create database**.
2. Selecciona la edición Standard y la base de datos predeterminada. Elige una ubicación europea apropiada para tu proyecto y usuarios (revisa disponibilidad, costes y requisitos de residencia; no se cambia fácilmente después).
3. Empieza en **modo producción**, no en modo de prueba abierto. No crees colecciones manualmente.
4. En la pestaña **Rules / Reglas**, sustituye las reglas iniciales por el contenido completo del archivo `firestore.rules` que acompaña a V53. Revisa y publica solo después de comprobarlo. No uses `allow read, write: if true` ni una regla global para cualquier usuario autenticado.
5. Recomendado: desplegar reglas e índices mediante CLI desde la raíz del repositorio. Antes de apuntar a producción, ejecuta las pruebas con emulador. Requiere Node.js y Java compatibles, y conexión para instalar las dependencias:

```bash
npm install
npx firebase emulators:exec --project demo-wortwald --only firestore "npm run test:rules"
```

El archivo de pruebas comprueba acceso propio, rechazo de invitado y de otra cuenta, revisión creciente, formato y tamaño de fragmentos. **Estas pruebas no se han ejecutado en el entorno que compiló V53**; ejecútalas en Codespaces o tu equipo y no actives cuentas reales si fallan. Después, para publicar al proyecto real:

```bash
npx firebase login
npx firebase deploy --only firestore:rules,firestore:indexes --project TU-ID-DE-PROYECTO
```

Sustituye `TU-ID-DE-PROYECTO`. No hace falta desplegar Hosting si usas GitHub Pages. `firestore.indexes.json` desactiva el índice automático del campo largo `chunks.data`. Si publicaste las reglas manualmente desde la consola, el despliegue CLI también las actualizará a las mismas reglas.

El UID de cada usuario solo accede a sus propios documentos. El cliente guarda copias comprimidas en fragmentos, con revisión y digest; los campos largos no deben usarse para consultas. La aplicación no usa Storage para guardar datos. Las reglas no autentican la veracidad académica del progreso del propio usuario, porque los exámenes se ejecutan en el cliente.

Documentación: https://firebase.google.com/docs/firestore/security/rules-conditions?hl=es y https://firebase.google.com/docs/firestore/manage-data/transactions

## 5. Conectar WortWald

Abre `docs/firebase-config.json` en tu repositorio. Su contenido inicial está desactivado. Sustituye `firebase` por los valores públicos exactos de tu aplicación web y cambia `enabled` a `true`. Debe ser JSON válido, sin comentarios. Ejemplo de formato (valores ficticios; no funcionan):

```json
{
  "enabled": true,
  "firebase": {
    "apiKey": "COPIA_TU_API_KEY_WEB",
    "authDomain": "TU-PROYECTO.firebaseapp.com",
    "projectId": "TU-ID-DE-PROYECTO",
    "storageBucket": "COPIA_EL_VALOR_DE_FIREBASE",
    "messagingSenderId": "COPIA_EL_VALOR_DE_FIREBASE",
    "appId": "COPIA_TU_APP_ID"
  }
}
```

Guarda y realiza el commit. GitHub Pages volverá a publicar el archivo. `firebase-config.json` no se guarda en caché offline: necesita conexión para iniciar sesión. No es necesario añadir Firebase Authentication a cada plataforma por separado; la PWA es una aplicación web.

En WortWald, entra en **Iniciar sesión / Registrarse → Continuar con Google**. Si quieres copiar el progreso del invitado o de un perfil local, marca la casilla de copia antes de conectar (no borra el original). Si ya existe progreso remoto y también tienes progreso local, el sistema te pedirá resolver el conflicto; descarga ambas copias antes de elegir. En un dominio nuevo, importa tu copia V52 desde Progreso, o cópiala al crear el perfil Google. No confíes en que se transfiera automáticamente el almacenamiento de un archivo local.

## 6. Pruebas reales imprescindibles

1. Entra con una primera cuenta Google. Completa una actividad y comprueba que en Mi cuenta aparece «Guardado en la nube». Espera seis segundos sin cambios o pulsa «Guardar ahora». En Firestore deberían aparecer `users/{uid}/wortwald/snapshot` y sus `chunks`.
2. Abre la misma URL en otro navegador o teléfono, inicia sesión con la misma cuenta y comprueba la recuperación del progreso. En un perfil nuevo sin datos, debería descargarse la copia remota. No uses simultáneamente ambos para avanzar durante la primera prueba.
3. Entra con una segunda cuenta Google. Debe tener un progreso separado. Verifica además las reglas con el emulador y que no puede acceder a la ruta del UID ajeno.
4. Prueba guardar sin conexión: la aplicación debe conservar el progreso local y reintentar al recuperar internet. Cierra y reabre después de sincronizar.
5. Provoca intencionadamente dos avances distintos antes de reconectar: debe aparecer una advertencia, no sobrescribirse una copia automáticamente. Descarga ambas y resuelve el conflicto expresamente.
6. Activa modo de pruebas: abre todos los videojuegos, juega y vuelve al modo normal. El progreso real y remoto no debe alterarse.
7. Cierra sesión. La copia local del perfil se conserva en ese navegador; no es una bóveda cifrada ni un mecanismo de aislamiento frente a quien controla el dispositivo. Para equipos compartidos, usa perfiles de navegador separados o elimina la copia local cuando ya hayas verificado la nube.
8. Revisa costes y cuota de Firestore, y configura alertas de presupuesto si activas facturación. Antes de publicar comercialmente, implementa privacidad, eliminación de cuenta y datos y procedimientos de recuperación. Los guardados automáticos de V53 son copias completas comprimidas con conflictos explícitos; no son todavía fusión por microlección.

## 7. Instalación Windows

- Abre la URL HTTPS publicada con tu navegador preferido. El lanzador `windows/Abrir_WortWald.cmd` permite introducir esa URL y abrirla mediante el navegador predeterminado de Windows; no fuerza Edge. Si Windows tiene Edge como navegador predeterminado, cambia la asociación en Configuración → Aplicaciones → Aplicaciones predeterminadas.
- Si el navegador admite PWA (por ejemplo, Chrome o Edge de escritorio), usa su opción **Instalar aplicación / Instalar página como aplicación** en la barra de direcciones o menú. El nombre exacto varía. Aparecerá el icono de WortWald en el sistema y se abrirá como una ventana independiente, con la misma interfaz. El navegador que realiza la instalación gestiona la PWA.
- Si el navegador preferido no permite instalar, utiliza la web normal o el lanzador. No hay EXE o MSI nativo firmado en esta entrega.
- El primer arranque necesita internet; guarda los recursos offline con la opción ya disponible de WortWald y verifica después una apertura sin internet. Firebase necesita internet para autenticar y sincronizar.

## 8. Instalación Android

- Abre la misma URL HTTPS en un navegador compatible con instalación de PWA, como Chrome para Android. En el menú, elige **Instalar aplicación / Añadir a pantalla de inicio**. En algunos navegadores se instala una aplicación web completa; en otros se crea un acceso directo.
- Entra desde el icono de WortWald. El diseño no cambia. Si falla la ventana de Google en la PWA, prueba desde la misma URL en el navegador que la instaló, permite ventanas emergentes y verifica que el perfil se reconoce después. El funcionamiento de OAuth en una PWA concreta debe validarse en el dispositivo.
- No hay APK firmado para instalar desde un archivo ni publicación en Google Play. Una futura distribución de APK/AAB necesita herramientas Android, la URL definitiva, firma y, en caso de TWA, verificación del dominio mediante Digital Asset Links. No se ha compilado ni probado aquí.

Documentación PWA: https://developer.mozilla.org/es/docs/Web/Progressive_web_apps/Guides/Installing

## 9. Estado de esta entrega

Código de PWA, autenticación, sincronización y reglas preparados. El proyecto Firebase real, su dominio y la publicación GitHub Pages dependen de la configuración anterior. Se han probado en Chromium las decisiones narrativas, restauración del modo de pruebas, códec de la copia remota y conflictos mediante un adaptador en memoria. No se ha verificado el flujo OAuth real, las reglas en el emulador oficial ni la instalación física en Windows/Android. No activar a usuarios externos hasta completar el apartado de pruebas reales.
