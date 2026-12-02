# XindeX Web

Adaptación para navegador de [XindeX Franky](https://github.com/deividqh/xindex_franky).

La aplicación conserva el motor Python del proyecto original y sustituye la lectura bloqueante de `input()` por un formulario web. Python se ejecuta en el propio navegador mediante PyScript y Pyodide; no hay servidor Python ni base de datos.

## Probar la aplicación

- Web publicada: <https://deividqh.github.io/xindex_web/>
- Versión CLI original: <https://github.com/deividqh/xindex_franky>

La primera carga tarda más porque el navegador descarga el entorno de Python. Cuando el estado cambia a **Python preparado**, se pueden escribir opciones como `a.1.1`, `b.1`, `?`, `??`, `help`, `<` o una búsqueda entre comillas.

## Ejecutar en local

No abras `index.html` con `file://`. Inicia un servidor HTTP desde la raíz del proyecto:

```powershell
python -m http.server 8000
```

Después abre <http://127.0.0.1:8000/>.

## Estructura

```text
xindex_web/
├── index.html              # Interfaz y carga de PyScript
├── styles.css              # Diseño adaptable de la terminal
├── pyscript.json           # Dependencias y archivos Python
├── web_app.py              # Controlador de eventos del navegador
├── funciones_over_main.py  # Funciones de la demostración original
└── XindeX/                 # Motor Python conservado
```

## Qué se ha adaptado

- `web_app.py` prepara los menús con las clases existentes de `XindeX`.
- El formulario HTML recibe cada comando y muestra su resultado sin recargar la página.
- La salida ANSI se limpia antes de insertarla en la terminal web.
- Los archivos Python se cargan desde el mismo repositorio mediante `pyscript.json`.

No se ha modificado `xindex_franky`. Esa versión continúa siendo la aplicación completa para consola.

## Límites del navegador

El navegador no ofrece los procesos del sistema ni los comandos propios de Windows que utiliza la versión CLI. Por ello, la versión web no ejecuta `multiprocessing`, demonios, `tasklist`, `findstr`, `stop` o `kill`. Cuando se solicita una de esas acciones, la terminal explica que debe usarse la versión CLI original.

## Dependencias web

PyScript instala en el navegador las versiones declaradas en `pyscript.json`:

- `colorama==0.4.6`
- `pyfiglet==1.0.4`

GitHub Pages solo sirve archivos estáticos; la ejecución Python ocurre dentro del navegador del visitante.
