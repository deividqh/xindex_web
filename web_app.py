import io
import re
from contextlib import redirect_stderr, redirect_stdout

from pyscript import document, when

import funciones_over_main as OVER
from XindeX.classXindeX import Over_Main


ANSI_PATTERN = re.compile(r"\x1b(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")
DISABLED_PREFIXES = ("=>", "[")
DISABLED_COMMANDS = ("list", "listar", "stop", "kill", "@", "$")

terminal_output = document.querySelector("#terminal-output")
runtime_status = document.querySelector("#runtime-status")
command_input = document.querySelector("#command-input")
command_submit = document.querySelector("#command-submit")


def clean_terminal_text(value):
    # ■ Safari muestra texto plano, por eso quitamos los códigos ANSI de Colorama.
    return ANSI_PATTERN.sub("", str(value)).replace("\r", "")


def capture_output(callback, *args, **kwargs):
    # ■ Conservamos los print originales y enviamos su salida a la terminal web.
    buffer = io.StringIO()
    with redirect_stdout(buffer), redirect_stderr(buffer):
        result = callback(*args, **kwargs)
    return result, clean_terminal_text(buffer.getvalue())


def append_output(value):
    text = clean_terminal_text(value)
    if not text:
        return

    current = terminal_output.textContent
    separator = "" if not current or current.endswith("\n") else "\n"
    terminal_output.textContent = f"{current}{separator}{text}"
    terminal_output.scrollTop = terminal_output.scrollHeight


def replace_output(value):
    terminal_output.textContent = clean_terminal_text(value)
    terminal_output.scrollTop = 0


def create_menu():
    # ■ Es el mismo menú demostrativo de over_main.py, sin iniciar su bucle input().
    menu = Over_Main(tipo_index="a", b_mode_all=True, b_loop=True)
    OVER.The_X_Men = menu

    menu.addX(
        titulo="Menu1",
        padre=None,
        ipadre=None,
        lst_items=[
            ("Historia", None),
            ("Geografia de España", None),
        ],
    )
    menu.addX(
        titulo="sub-hist",
        padre="Menu1",
        ipadre="Historia",
        lst_items=[
            ("Historia Medieval", None),
            ("Guerra Mundial", None),
            ("Guerra Civil Española", None),
        ],
    )
    menu.addX(
        titulo="sub-geograf",
        padre="Menu1",
        ipadre="Geografia de España",
        lst_items=[
            ("Rios de España", OVER.oceanos),
            ("Sistemas Montañosos", OVER.montañas),
        ],
    )
    menu.addX(
        titulo="sub-hist-I",
        padre="sub-hist",
        ipadre="Historia Medieval",
        lst_items=[
            ("Alta Edad Media", OVER.alta_edad),
            ("Baja Edad Media", OVER.baja_edad),
        ],
    )
    menu.addX(
        titulo="sub-hist-II",
        padre="sub-hist",
        ipadre="Guerra Mundial",
        lst_items=[
            ("Primera Guerra Mundial", lambda: OVER.guerra_mundial(1)),
            ("Segunda Guerra Mundial", lambda: OVER.guerra_mundial(2)),
        ],
    )
    return menu


def prepare_menu(menu):
    # ■ Reutilizamos los módulos internos de mystyca, pero no entramos en su while True.
    menu.head_datapush = "XindeX Web"
    menu.pad_x = 5
    menu.menu_dvd = menu.get_menudvd(titulo="Menu1")
    menu.load_modulo_gentico_x(titulo="Menu1")

    _, output = capture_output(
        menu.load_modulo_impresion_x,
        menu_dvd=menu.menu_dvd,
        lista_m_i_l_a_n_p_i_f=menu.lst__men_itm_lev_ape_name_padr_ipadr_func,
        lst_keys=menu.lst_keys,
        lst_opts_ok=menu.lst_opts_ok,
    )
    return output


def response_dictionary(command):
    response = {
        "pre": None,
        "respuesta": command,
        "pos": None,
        "xindex": None,
    }

    if command in ("<", "?", "??", "help", "#"):
        return response

    if command.startswith("="):
        response["pre"] = "="
        response["respuesta"] = command[1:].strip()
    elif command.startswith('"') and command.endswith('"') and len(command) > 1:
        response["pre"] = '"'
        response["respuesta"] = command[1:-1].strip()
        response["pos"] = '"'

    if response["pre"] is None or response["pre"] == "=":
        response["xindex"] = MENU.get_xindex(
            menu_dvd=MENU.menu_dvd,
            dicc_respuesta=response,
            lista_m_i_l_a_n_p_i_f=MENU.lst__men_itm_lev_ape_name_padr_ipadr_func,
        )

    return response


def process_command(command):
    normalized = command.strip()

    if not normalized:
        return "Escribe una opción antes de ejecutar."

    if normalized == "<<<":
        return "La sesión web permanece abierta. Escribe < para volver a mostrar el menú."

    lowered = normalized.lower()
    if normalized.startswith(DISABLED_PREFIXES) or lowered.startswith(DISABLED_COMMANDS):
        return (
            "Este comando utiliza procesos, entrada secundaria o funciones de Windows. "
            "Está disponible en la versión CLI original."
        )

    if normalized == "<":
        return prepare_menu(MENU)

    response = response_dictionary(normalized)
    is_direct_command = normalized in ("?", "??", "help", "#")
    is_text_search = response["pre"] == '"'

    if response["xindex"] is None and not is_direct_command and not is_text_search:
        return f"Opción no encontrada: {normalized}"

    _, output = capture_output(
        MENU.terminator_executor,
        dicc_respuesta=response,
        titulo_menu=MENU.menu_dvd.titulo,
    )
    return output or f"Comando procesado: {normalized}"


@when("submit", "#command-form")
def submit_command(event):
    event.preventDefault()
    command = str(command_input.value)
    append_output(f"\n> {command}\n")

    try:
        append_output(process_command(command))
    except Exception as error:
        append_output(f"Error al procesar el comando: {error}")

    command_input.value = ""
    command_input.focus()


try:
    MENU = create_menu()
    initial_output = prepare_menu(MENU)
    replace_output(initial_output or "XindeX Web preparado. Escribe una opción.")
    runtime_status.textContent = "Python preparado"
    runtime_status.dataset.state = "ready"
    command_input.disabled = False
    command_submit.disabled = False
    command_input.focus()
except Exception as error:
    replace_output(f"No se pudo iniciar XindeX Web:\n{error}")
    runtime_status.textContent = "Error de inicio"
    runtime_status.dataset.state = "error"
