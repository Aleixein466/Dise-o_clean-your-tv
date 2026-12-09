# Diseño Clean Your TV · estilo cerezo

Una versión **no oficial** de [CleanYourTV](https://github.com/Gathin23/cleanyourtv) con otro diseño para la
pantalla de inicio de Android TV / Google TV: menús y ajustes de **vidrio translúcido redondeado en rosa cerezo**,
un **dock de una sola fila que se desplaza**, una barra de **música en reproducción** y **pétalos** que caen sobre el
fondo.

La idea de la interfaz de ajustes y del dock de una fila viene de
[cleanyourtv-temas](https://github.com/GrimmDev-Glitch/cleanyourtv-temas) de GrimmDev; aquí está rehecha con otros
colores y formas más suaves. Para el proyecto original, su limpieza de publicidad y su soporte, ve a
[github.com/Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv) (su README está en
[`README.cleanyourtv.md`](README.cleanyourtv.md)).

Probado en un **JLC 2K Google TV (Android 14)**.

## Antes y después

Las capturas son de la TV real. El fondo está desenfocado y se taparon el nombre de la red Wi-Fi, la música y algunas
apps.

**Inicio: de dock con cuadrícula a una sola fila que se desplaza**

| Antes | Después |
|---|---|
| ![Inicio antes: dock y cuadrícula de apps](diseno/inicio-antes.jpg) | ![Inicio después: todas las apps en una fila](diseno/inicio-despues.jpg) |

**Panel de Ajustes: primera versión (bloques rectos, estilo Edgerunners) y versión final (vidrio suave)**

| Antes | Después |
|---|---|
| ![Panel de ajustes con bloques rectos](diseno/panel-antes.jpg) | ![Panel de ajustes de vidrio redondeado](diseno/panel-despues.jpg) |

**Ajustes del lanzador**

| Antes | Después |
|---|---|
| ![Ajustes del lanzador con bloques rectos](diseno/ajustes-antes.jpg) | ![Ajustes del lanzador con píldoras redondeadas](diseno/ajustes-despues.jpg) |

**Menú nuevo del botón de Internet** (primera versión; la final usa el mismo vidrio redondeado del panel)

![Menú de red con la red actual y Redes e Internet](diseno/red-menu.jpg)

## Qué cambia respecto a CleanYourTV

- **Menús y ajustes con vidrio cerezo.** Entradas, el panel de Ajustes, la biblioteca de apps, las tarjetas y
  *Ajustes del lanzador* usan vidrio oscuro translúcido con esquinas redondeadas y un borde claro tenue, como la banda
  del dock. La opción enfocada es una píldora rosa cerezo; la elegida, un tinte rosa con borde fino. Ajustes del
  lanzador tiene un fondo en degradado ciruela. Toda la paleta está en un solo archivo:
  [`launcher/app/src/main/res/values/skin_colors.xml`](launcher/app/src/main/res/values/skin_colors.xml).
- **Menú del botón de Internet** (`network_button_panel`, apagado por defecto). El botón con el nombre del Wi-Fi
  despliega un menú con la red actual y su estado (Conectado, Sin Internet o Sin conexión) y *Redes e Internet*, en
  vez de saltar directo a los ajustes de Google TV.
- **Barra de música** (`now_playing`): portada, canción y controles bajo el reloj mientras suena algo. Adaptada del
  PR #2730 de CleanYourTV.
- **Pétalos de cerezo** (`falling_petals`) cayendo sobre el fondo, a 20 fps para no cargar la TV.
- **Dock de una fila** y el **panel de Ajustes** del launcher ya existían en CleanYourTV: aquí solo se encienden en
  el tema (ver abajo).

No hay blur real: la mayoría de TVs no lo soportan y cuesta mucho en equipos de 1 GB de RAM. El efecto es vidrio
translúcido, igual que el dock. Estos cambios se aplican a todos los temas del launcher y el APK queda por encima del
límite de tamaño del proyecto original, así que esta versión no se envía como PR.

## El tema

Crea una carpeta para tu tema (las que empiezan con `mi-` no se suben a GitHub) con este `config.json`, y pon tu fondo
como `wallpaper.jpg` en la misma carpeta (usa una imagen tuya o con permiso):

```json
{
  "wallpaper": true,
  "wallpaper_dim": 30,
  "dock_opacity": 70,
  "single_row": true,
  "dock_band_all": true,
  "settings_button_panel": true,
  "settings_key_panel": true,
  "network_button_panel": true
}
```

| Clave | Qué hace |
|---|---|
| `single_row` | Todas las apps en una sola fila que se desplaza de lado, sin cuadrícula debajo. |
| `dock_band_all` | La banda de vidrio del dock va detrás de toda la fila. |
| `settings_button_panel` | El botón Ajustes de la pantalla abre el panel del launcher (con este estilo) y no los ajustes de Google TV. |
| `settings_key_panel` | Lo mismo para el botón de ajustes del control remoto. |
| `network_button_panel` | El botón de Internet abre su menú en vez de los ajustes de red. |

Aplícalo con `tools/theme.sh` (Mac/Linux) o `tools\theme.ps1` (Windows), como explica
[`themes/README.md`](themes/README.md).

## Fondos de cerezos

Cinco fondos nocturnos de cerezos, dibujados por código para este diseño (1280×720, dominio público CC0). Puedes
usarlos libremente:

| | | |
|---|---|---|
| ![Luna](diseno/fondos/wallpapers/01-luna.jpg) | ![Atardecer](diseno/fondos/wallpapers/02-atardecer.jpg) | ![Pagoda](diseno/fondos/wallpapers/03-pagoda.jpg) |
| ![Lago](diseno/fondos/wallpapers/04-lago.jpg) | ![Paseo](diseno/fondos/wallpapers/05-paseo.jpg) | |

Para ponerlos:

- **Uno fijo:** copia el que quieras a la carpeta de tu tema como `wallpaper.jpg`.
- **Que vayan cambiando:** copia la carpeta [`diseno/fondos/wallpapers`](diseno/fondos/wallpapers) dentro de tu tema
  (queda `themes/mi-cerezo/wallpapers/`) y añade al `config.json` `"wallpaper_rotation_minutes": 30` y
  `"wallpaper_order": "shuffle"`.
- **Volver a generarlos** (o cambiarles los colores): `tools/venv/bin/python diseno/fondos/make_wallpapers.py`
  (en Windows `tools\venv\Scripts\python`).

El fondo de las capturas de arriba es un fotograma del
[Cherry Blossom Live Wallpaper de LiveLayer](https://livelayerapp.com/wallpaper/cherry-blossom-live-wallpaper/).
No se incluye en el repo porque es de otro sitio; si te gusta, descárgalo desde su página y ponlo como
`wallpaper.jpg` en tu tema.

## Instálalo con un asistente de IA (prompt)

Copia este prompt en un asistente que pueda usar la terminal de tu computadora (Claude Code, Gemini CLI, Codex). Los
chats del navegador no sirven: no pueden conectarse a la TV.

```text
Quiero en mi Android TV / Google TV el diseño "estilo cerezo" de este repo: menús y ajustes de vidrio translúcido
redondeado en rosa cerezo, el dock de una sola fila que se desplaza, el menú del botón de Internet, la barra de música
y los pétalos. Trabaja en mi TV real por ADB y comprueba cada cambio con capturas sacadas de la TV. Háblame en
español y en palabras sencillas. Pregúntame antes de cualquier cosa que dependa de mis gustos, antes de descargar
algo y antes de aceptar licencias.

El proyecto está en https://github.com/Aleixein466/Dise-o_clean-your-tv. Clónalo y trabaja desde esa carpeta con sus
scripts de tools/ y launcher/, sin escribir los tuyos. Antes de empezar lee README.md, AGENTS.md, PROMPT.md y
themes/README.md, y respeta todas las reglas de seguridad de AGENTS.md y PROMPT.md.

1. Compatibilidad: pregúntame marca, modelo y sistema de mi computadora. Necesita Android TV o Google TV con Android
   8 o más (ro.build.version.sdk 26 o más); si no lo es, detente y explícamelo. Busca mi modelo en examples/.
2. Conexión y respaldo: guíame para activar la Depuración por USB, conéctate como dice PROMPT.md y haz el respaldo de
   "Back up first" antes de cambiar nada.
3. Limpieza (opcional): pregúntame si quiero quitar publicidad y rastreo; si digo que sí, sigue PROMPT.md al pie de
   la letra (desactivar, nunca desinstalar, por tandas pequeñas, preguntándome por mis apps).
4. Launcher: compílalo e instálalo con launcher/build-and-install.sh (HOME_KEY_SERVICE=1 si hace falta), respetando
   la sección "Launcher" de PROMPT.md, y confirma con mFocusedApp que quedó como inicio. Lint sin errores.
5. Tema: crea themes/mi-cerezo con el config.json de la sección "El tema" del README. Pregúntame qué apps quiero en
   el dock y en qué orden (dock_apps) y qué fondo uso; revisa que sea mío o con permiso y pásalo por
   tools/strip_meta.py antes de guardarlo como wallpaper.jpg. Aplícalo con tools/theme.sh o tools\theme.ps1.
6. Barra de música: actívala con cmd notification allow_listener com.gathin.tvhome/.GuardRevival y pídeme que ponga
   algo a sonar para comprobarla.
7. Comprueba con capturas: Inicio, el dock desplazándose a la derecha, el menú de Entradas, el de Internet, el panel
   de Ajustes y Ajustes del lanzador. Si quiero otros colores, cambia solo
   launcher/app/src/main/res/values/skin_colors.xml, recompila y vuelve a instalar. Pídeme que pruebe los botones
   reales del control (Inicio, Ajustes, Atrás) y reinicia la TV una vez para confirmar que todo sigue igual.
8. Cierra la depuración como dice PROMPT.md (revocar autorizaciones, apagar la depuración USB e inalámbrica, y
   tools/adb-closed.py debe decir "closed" también después de reiniciar). Al final dame un resumen de lo que hiciste
   y de cómo deshacerlo.
```

## Deshacer

- Quitar el tema y volver al aspecto normal del launcher: `tools/theme.sh --reset` (o `tools\theme.ps1 -Reset`).
- Volver al inicio original de la TV y reactivar lo desactivado: [`docs/restore.md`](docs/restore.md).

## Créditos y licencia

Basado en [CleanYourTV](https://github.com/Gathin23/cleanyourtv) (licencia MIT, ver [`LICENSE`](LICENSE)). La
interfaz de ajustes y el dock de una fila se inspiran en
[cleanyourtv-temas](https://github.com/GrimmDev-Glitch/cleanyourtv-temas) de GrimmDev. La barra de música viene del
PR #2730 de CleanYourTV. Proyecto hecho por fans, sin relación oficial con esos proyectos.
