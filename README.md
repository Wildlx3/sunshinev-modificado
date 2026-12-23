# Parche de EternalReSunshine 1.1.4

Este repositorio aplica tres parches al [host original](https://github.com/AlkaidLab/foundation-sunshine/tree/6b66314222bea5d8ac6ed4fbf4adecedde7d1a9d), al [panel Tauri original](https://github.com/AlkaidLab/foundation-panel/tree/46a7339b407842aaffffa24d772335edb8264f41) y a [foundation-ui](https://github.com/AlkaidLab/foundation-ui/tree/b7faf803ba1beed9327bbcf4bbc78f2d80082a41). La interfaz Vue, el servidor C++, los idiomas y el protocolo de streaming provienen de AlkaidLab.

## Cambios de la versión 1.1.4

Con el inicio automático del host activado, el panel identifica su copia de Sunshine por ruta. Si Windows deniega iniciar el servicio de esa instalación, el panel vuelve a comprobar su estado antes de arrancar el host con la cuenta actual. No instala servicios, no modifica sus permisos y respeta los servicios deshabilitados. El modo de usuario requiere una carpeta donde la cuenta pueda escribir en `config` y solo funciona durante la sesión.

Si aparece «El host no responde», revisa el registro del panel. `credential-denied` indica que Windows denegó leer la credencial local y `credential-missing` que aún no se encontró. Comprueba que ambos ejecutables pertenezcan a la misma carpeta y que la cuenta pueda usar `config`. No compartas el archivo `local-auth.token`.

## Cambios de la versión 1.1.3

En Windows portátil, Pantalla grande usa la ruta absoluta del panel de la misma instalación. La entrada original de Moonlight y la acción de la bandeja abren el panel con `--desktop`. Al finalizar la aplicación se envía `--close-desktop` y se esperan hasta cinco segundos por el proceso que entrega la orden. Se mantienen la ejecución del servicio y los comandos personalizados.

Para verificarlo, abre Sunshine sin elevar, inicia Pantalla grande desde Moonlight y comprueba que se muestre la interfaz de TV. Finaliza la aplicación desde Moonlight y comprueba que se cierre la ventana de TV y que el panel siga en la bandeja. En la configuración original, `.\assets\gui\sunshine-gui.exe --desktop` va en **Comandos separados** y `.\assets\gui\sunshine-gui.exe --close-desktop` en **Deshacer comando**. El campo **Hacer comando** queda vacío.

## Cambios de la versión 1.1.2

El panel portátil se inicia directamente desde `assets/gui/sunshine-gui.exe` con los permisos del host, sin pedir salir del grupo de procesos de Windows. Esto evita el error 5 cuando el grupo prohíbe esa operación. No se modifican el servicio, los permisos de archivos, las reglas de seguridad ni el lanzamiento de juegos.

Para probarlo, cierra ambas aplicaciones, extrae el ZIP completo en una carpeta nueva y abre `sunshine.exe` desde tu cuenta normal. Comprueba que aparece el icono en la bandeja y que el registro muestra `Portable GUI started with host permissions`. Si aparece `Portable GUI launch failed`, la misma línea incluye el archivo, el código Win32 y si el host pertenece a un grupo. Un bloqueo de ejecución del propio archivo seguirá vigente.

## Cambios de la versión 1.1.1

- Acerca de conserva Desarrolladores y el enlace «Todas las contribuciones». Se retiran la galería de colaboradores y los enlaces a QQ e Incidencias.
- Ayuda conserva las tarjetas de actualizaciones y diagnóstico. Se eliminan los accesos a descargas de clientes y al sitio oficial, así como la fila de descargas de Transmisión. La instalación desde «Conectar un dispositivo» sigue disponible.

## Cambios de la versión 1.1.0

- EternalReSunshine conserva los ejecutables, el servicio y las rutas de configuración de Sunshine. Se mantienen los créditos y la identificación de la base original.
- En **Acerca de**, **Proyecto original** consulta solo al pulsar la última versión estable de AlkaidLab en GitHub y la compara con la base 2026.1222.211102. Es una consulta informativa. **Parche** consulta las versiones estables de este repositorio por separado.
- El parche de traducción en `src/locale/eternalEs.js` forma parte de `foundation-ui.patch` y amplía el español de Acerca de, la barra superior, la búsqueda y la vinculación. Otras pantallas pueden conservar textos en inglés.
- Se retiran Mita AI, las acciones de análisis de registros con IA, la observación de escritorio, el acceso al texto seleccionado y las tarjetas Sitio y Bilibili. Se conserva el diagnóstico local. La mascota se puede abrir desde la bandeja. Sus frases y el atajo global se desactivan por defecto. Las preferencias explícitas anteriores se respetan, salvo la observación de escritorio, que ya no está disponible.

## Compilar en Windows x64

En **Actions → EternalReSunshine para Windows x64 → Run workflow**, elige main. También se ejecuta al cambiar parches o la revisión base. Una ejecución correcta guarda **EternalReSunshine-Windows-x64** en Artifacts. Extrae Sunshine.zip en una carpeta nueva, inicia sunshine.exe y abre [el panel web](https://localhost:47990) si usas el puerto predeterminado. No mezcles el ZIP con una instalación anterior ni ejecutes dos hosts a la vez.

El flujo compila el panel de escritorio en Rust y Vue con la revisión que el host fija en su submódulo. El ZIP debe contener `assets/gui/sunshine-gui.exe`, `assets/gui/alkaidlab-plugin-stylus.dll` y la web. Se usa la bandeja Tauri. El flujo falla si falta el panel local. La descarga de un panel precompilado está deshabilitada.

Se intentan descargar los controladores públicos al compilar. Si falta alguno, el ZIP puede generarse sin él. RTX Video HDR requiere el SDK privado y queda desactivado. El paquete se genera sin firma y sin instalador.

## Actualizaciones y publicación

En **Actions → EternalReSunshine para Windows x64 → Run workflow**, selecciona **main**. La casilla **Publicar EternalReSunshine 1.1.4** está desmarcada de forma predeterminada. Al marcarla, un trabajo separado publica el ZIP verificado y su SHA-256 con la etiqueta estable v1.1.4. El proceso rechaza una etiqueta ya existente. Los envíos a main solo generan el artefacto.

El panel y la web comprueban la versión del parche al solicitarlo en [GitHub Releases](https://github.com/Wildlx3/sunshinev-modificado/releases). Solo se admiten versiones estables de tres números. La API anónima no puede leer un repositorio privado. En ese caso el panel abre Releases en el navegador y la web ofrece el enlace. Inicia sesión con una cuenta que tenga acceso para comparar y descargar el ZIP. La aplicación no guarda credenciales de GitHub ni instala automáticamente paquetes del proyecto base.

## Dependencias de Windows

Aunque el host se compila con Clang, MSYS2 UCRT64 también necesita GCC y sus bibliotecas de ejecución. El archivo `sunshine.patch` fija los ocho paquetes de la familia GCC en `16.2.0-8` para que pacman los instale juntos. Al actualizar GCC, revisa las dependencias con versión exacta de `gcc` y `gcc-libs` y actualiza sus versiones y sumas SHA-256 en `scripts/ci/msys2-pins.txt` con los datos del [repositorio UCRT64](https://repo.msys2.org/mingw/ucrt64/).

## Caché de compilación

La primera ejecución compila y guarda el panel, sus dependencias de Rust y hasta 2 GB de objetos de C y C++. Las siguientes consultan estas cachés antes de compilar. En el resumen de Actions se indica si se recuperó el panel y cuántas compilaciones aprovechó ccache. Las pruebas, el enlace del servidor, la creación del ZIP y su verificación siguen ejecutándose.

El panel se reutiliza al coincidir la versión de la imagen de Windows, el flujo, la revisión del panel, sus cambios locales y el contenido de dist. Si cambia la interfaz, Tauri la incorpora al recompilar. La caché de dependencias de Rust se separa por imagen, versión de Rust y manifiestos y bloqueos de Cargo. Para C y C++, ccache comprueba el compilador, los argumentos, el código y las cabeceras. Si GitHub descarta una caché, el flujo vuelve a compilar. Para invalidar manualmente una familia de cachés, cambia su prefijo de v1 a v2 tanto al recuperar como al guardar.

## Alcance

- El panel mantiene la interfaz, el asistente, los controles para dispositivos, el emparejamiento QR, la barra de herramientas, la sincronización del portapapeles y la recuperación de WebView2. Se quitan el envío de eventos, el informe de estadísticas del portapapeles, la subida de volcados y las consultas periódicas de respuestas o actividad de GitHub.
- La comprobación del parche es manual. ControllerMeta conserva su consulta independiente a petición.
- Las tarjetas de clientes usan datos locales. Al pedir los archivos de un cliente, incluso mediante un enlace directo a su ficha, se consulta su versión en www.alkaidlab.com. El panel comparte la respuesta para evitar consultas repetidas. La página de presentación conserva un enlace al historial de estrellas y un botón para buscar versiones.
- ControllerMeta consulta la API de GitHub y usa el enlace de la publicación oficial. Se respeta el proxy del sistema. Si GitHub está bloqueado, la descarga puede fallar porque se retiraron los intermediarios automáticos.
- Las frases de la mascota se leen del proyecto. El flujo descarga la imagen de la mascota durante la compilación y verifica su SHA-256. Si la imagen cambia o falla la descarga, se usa el dibujo de respaldo original. La aplicación no consulta el servidor de imágenes al abrirse ni cada media hora.

- El host no inicia el servicio de estadísticas ni sus sondas. Quedan sin transporte los eventos, reportes de fallos, volcados, registros y capturas de diagnóstico. Sparxie Launch tampoco inicia su gestor de reportes. Los valores antiguos de consentimiento no reactivan estos envíos.
- La web mantiene las vistas originales. No carga el emisor de eventos, los sondeos de respuestas ni los anuncios remotos. Se ocultan los interruptores de telemetría. Se retiraron los accesos a informes de errores, anuncios y solicitudes de estrellas. Se mantienen los diagnósticos locales.
- Al abrir la web se consulta la versión local. La información de Foundation Sunshine se conserva en Acerca de junto con la versión del parche.
- Se omite la búsqueda de arte de Sparxie al arrancar. Las reglas remotas de identificación de clientes, STUN y la comprobación externa de puertos quedan desactivados **por defecto**. Si migras una configuración, comprueba estos valores y reinicia el host.

```ini
client_fingerprint_remote_rules = false
network_external_check = disabled
stun_servers = none
```

Se conservan los registros locales, el descubrimiento de red, la vinculación y las funciones que necesitan Internet al usarlas, como las descargas de clientes, los enlaces, las portadas y los webhooks configurados. El parche no aplica un cortafuegos ni limita las conexiones a LAN o Tailscale. No elimina archivos de diagnósticos anteriores.

## Reproducir y mantener

Desde la carpeta de este repositorio, con Bash, Git, Python 3, Node de la versión indicada por el proyecto y npm, usa tres directorios hermanos nuevos.

```bash
set -eu
git init ../sunshine-base
git -C ../sunshine-base fetch --depth=1 https://github.com/AlkaidLab/foundation-sunshine.git "$(cat UPSTREAM)"
git -C ../sunshine-base checkout --detach FETCH_HEAD
git init ../ds5-ui-m3e
git -C ../ds5-ui-m3e fetch --depth=1 https://github.com/AlkaidLab/foundation-ui.git "$(cat ../sunshine-base/scripts/ci/foundation-ui.sha)"
git -C ../ds5-ui-m3e checkout --detach FETCH_HEAD
git init ../foundation-panel
panel=$(git -C ../sunshine-base rev-parse HEAD:src_assets/common/sunshine-control-panel)
git -C ../foundation-panel fetch --depth=1 https://github.com/AlkaidLab/foundation-panel.git "$panel"
git -C ../foundation-panel checkout --detach FETCH_HEAD
python3 apply.py ../sunshine-base
patches=$PWD
cd ../sunshine-base
npm ci --prefix ../ds5-ui-m3e
npm ci
npm run lint:webui
npm run test:webui
SUNSHINE_SOURCE_ASSETS_DIR="$PWD/src_assets" SUNSHINE_ASSETS_DIR="$PWD/build" npm run build
export WEB_UI_SRC="$PWD/src_assets/common/assets/web"
export SETTINGS_DATA_DIR="$WEB_UI_SRC/config/settingsData"
export PANEL_REQUIRE_SETTINGS_DATA=1
cd ../foundation-panel
# Selecciona Node 24.22.3 para el panel.
npm ci
git apply --directory=node_modules/foundation-ui "$patches/foundation-ui.patch"
npm run test:renderer
npm run build:renderer
```

La prueba local usa la mascota de respaldo. Cada npm ci del panel reinstala su biblioteca y requiere volver a aplicar foundation-ui.patch en node_modules. El flujo de Windows incluye los pasos nativos y las opciones de CMake. Para actualizar, revisa los cambios de red de los tres proyectos, regenera los tres diffs con git diff y actualiza UPSTREAM. El script comprueba las tres revisiones y la aplicabilidad antes de editar. Conserva las licencias y avisos de los tres proyectos al redistribuirlos.

## Comprobación en un equipo real

En la consola del navegador autenticado ejecuta `await (await fetch('/api/telemetry/status')).json()`. Comprueba que active, usage y errors son falsos. En Red revisa que al recargar Inicio no haya envíos a /api/telemetry/events ni consultas automáticas de versiones. Comprueba que se abra el panel desde la bandeja y que muestre los ajustes. Prueba el QR, el portapapeles y los controladores que uses. Para revisar los procesos nativos captura también el tráfico de sunshine.exe, sunshine-gui.exe y sus procesos WebView2 al iniciar, emparejar y cerrar. El entorno de Microsoft WebView2 y los controladores externos tienen su propio comportamiento de red. Las pruebas de código y web no sustituyen esa comprobación.
