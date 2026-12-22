# Foundation Sunshine · parche de privacidad

Este repositorio aplica dos diffs al [host original](https://github.com/AlkaidLab/foundation-sunshine/tree/6b66314222bea5d8ac6ed4fbf4adecedde7d1a9d) y a [foundation-ui](https://github.com/AlkaidLab/foundation-ui/tree/b7faf803ba1beed9327bbcf4bbc78f2d80082a41). La interfaz Vue, el servidor C++, los idiomas y el protocolo de streaming provienen de AlkaidLab.

## Compilar en Windows x64

En **Actions → Sunshine privado para Windows x64 → Run workflow**, elige main. También se ejecuta al cambiar parches o la revisión base. Una ejecución correcta guarda **Sunshine-privado-Windows-x64** en Artifacts. Extrae Sunshine.zip en una carpeta nueva, inicia sunshine.exe y abre [el panel web](https://localhost:47990) si usas el puerto predeterminado. No mezcles el ZIP con una instalación anterior ni ejecutes dos hosts a la vez.

La compilación portable usa la bandeja C++ original. Excluye el panel Tauri precompilado y su complemento de lápiz, porque tienen un ciclo de distribución independiente. Las acciones exclusivas de ese panel, como algunas operaciones sobre controladores, pueden requerir instalación manual. Se intentan descargar los controladores públicos al compilar. Si falta alguno, el ZIP puede generarse sin él. RTX Video HDR requiere el SDK privado y queda desactivado. El paquete se genera sin firma y sin instalador.

## Alcance

- El host no inicia el servicio de estadísticas ni sus sondas. Quedan sin transporte los eventos, reportes de fallos, volcados, registros y capturas de diagnóstico. Sparxie Launch tampoco inicia su gestor de reportes. Los valores antiguos de consentimiento no reactivan estos envíos.
- La web mantiene las vistas originales. No carga el emisor de eventos, los sondeos de respuestas ni los anuncios remotos. Se ocultan los interruptores de telemetría. Algunos botones de comentarios de la biblioteca original siguen visibles. El envío por telemetría no funciona en esta edición.
- Al abrir la web se consulta la versión local. Una comprobación manual consulta las versiones del proyecto original en GitHub. Instalar una versión oficial por separado pierde los cambios del parche.
- Se omite la búsqueda de arte de Sparxie al arrancar. Las reglas remotas de identificación de clientes, STUN y la comprobación externa de puertos quedan desactivados **por defecto**. Si migras una configuración, comprueba estos valores y reinicia el host.

```ini
client_fingerprint_remote_rules = false
network_external_check = disabled
stun_servers = none
```

Se conservan los registros locales, el descubrimiento de red, la vinculación y las funciones que necesitan Internet al usarlas, como las descargas de clientes, los enlaces, las portadas, las integraciones de IA y los webhooks configurados. El parche no aplica un cortafuegos ni limita las conexiones a LAN o Tailscale. No elimina archivos de diagnósticos anteriores.

## Reproducir y mantener

Desde la carpeta de este repositorio, con Bash, Git, Python 3, Node de la versión indicada por el proyecto y npm, usa dos directorios hermanos nuevos.

```bash
set -eu
git init ../sunshine-base
git -C ../sunshine-base fetch --depth=1 https://github.com/AlkaidLab/foundation-sunshine.git "$(cat UPSTREAM)"
git -C ../sunshine-base checkout --detach FETCH_HEAD
git init ../ds5-ui-m3e
git -C ../ds5-ui-m3e fetch --depth=1 https://github.com/AlkaidLab/foundation-ui.git "$(cat ../sunshine-base/scripts/ci/foundation-ui.sha)"
git -C ../ds5-ui-m3e checkout --detach FETCH_HEAD
python3 apply.py ../sunshine-base
cd ../sunshine-base
npm ci --prefix ../ds5-ui-m3e
npm ci
npm run lint:webui
npm run test:webui
SUNSHINE_SOURCE_ASSETS_DIR="$PWD/src_assets" SUNSHINE_ASSETS_DIR="$PWD/build" npm run build
```

El flujo de Windows incluye los pasos nativos y las opciones de CMake. Para actualizar, revisa los cambios de red de ambos proyectos, regenera los dos diffs con git diff y actualiza UPSTREAM. El script comprueba los dos commits y la aplicabilidad antes de editar. Conserva las licencias y avisos de ambos proyectos al redistribuirlos.

## Comprobación en un equipo real

En la consola del navegador autenticado ejecuta `await (await fetch('/api/telemetry/status')).json()`. Comprueba que active, usage y errors son falsos. En Red revisa que al recargar Inicio no haya envíos a /api/telemetry/events ni consultas automáticas de versiones. Para revisar el proceso nativo captura también su tráfico al iniciar y emparejar Moonlight. Las pruebas de código y web no sustituyen esa comprobación.
