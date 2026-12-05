# Official
import importlib
import time
import subprocess
import sys
import random
import ctypes
import winsound
import pathlib

#========================================================================================#
version = "2.3.1"
date = "12/5/2026"

project_name_global = ""

#========================================================================================#
# Installs everything properly so other functions operate
def init(project_name="Project Name", *, delay=random.randint(1,9)):
    print_spacing()

    global project_name_global
    project_name_global = project_name

    # Third-party
    global termcolor
    try_import("termcolor", safe_print=True)
    import termcolor

    global colorama
    try_import("colorama")
    import colorama

    # Find the main program, fallback to the file, or output nothing
    name_target = "Main.py"
    file_main = getattr(sys.modules["__main__"], "__file__", None)
    if not file_main:
        file_main = ""

    try:
        # Ignore the error
        name_main = pathlib.Path(file_main).resolve()
        if name_main.name != name_target:
                name_main.rename(name_main.with_name(name_target))
    except:
        print_error("Unable to fix main file name", info=name_main.name)

    console_title_info("Starting")
    winsound.MessageBeep(winsound.MB_OK)
    time.sleep(delay)
    colorama.init()

# Ends the script
def end(reason="", *, extra="", delay=random.randint(2,18)):
    ctypes.windll.user32.ShowWindow(ctypes.windll.user32.GetAncestor(ctypes.windll.kernel32.GetConsoleWindow(),3),1)
    winsound.MessageBeep(winsound.MB_ICONHAND)

    # Red, Orange
    colors = [(196, 61, 51), (242, 202, 181), (240, 228, 221)]

    if extra:
        print(termcolor.colored("End", colors[0]) + " : " + termcolor.colored(f"[{reason}]", colors[1]) + " " + termcolor.colored(f"[{extra}]", colors[2]))
    else:
        print(termcolor.colored("End", colors[0]) + " : " + termcolor.colored(f"[{reason}]", colors[1]))

    console_title_info("Quitting")

    time.sleep(delay)
    exit()

#========================================================================================#
# Title updater
def console_title_info(text="Unknown"):
    ctypes.windll.kernel32.SetConsoleTitleW(f"{project_name_global} : {text}")

#========================================================================================#
# Attempts importing
def try_import(module="", *, name="", safe_print=False):

    errors = (subprocess.CalledProcessError, ModuleNotFoundError)

    if not module:
        print_error("Tried to import null", info=module, safe=safe_print)
        return

    try:
        return importlib.import_module(module)
    
    except ImportError:
        print_warning("Missing module, attempting install!", info=module, safe=safe_print)

        try:
            subprocess.run([sys.executable, "-m", "pip", "--disable-pip-version-check", "install", name or module], check=True, stdin=subprocess.DEVNULL, timeout=180)
            importlib.invalidate_caches()
            return importlib.import_module(module)

        except errors as error:
            end("Unable to import", extra=f"{error}")

#========================================================================================#
# Prints an error
def print_error(text="", *, info="", safe=False):
    type = 'Error'

    # Red, Orange
    colors = [(219, 10, 10), (235, 106, 48), (242, 136, 88)]

    message = f"{type}" + " : " + f"[{text}]"
    if info:
        message += " " + f"[{info}]"

    if not safe:
        message = termcolor.colored(f"{type}", colors[0]) + " : " + termcolor.colored(f"[{text}]", colors[1])
        if info:
            message += " " + termcolor.colored(f"[{info}]", colors[2])

# Logs and debugging
def print_debug(text="", *, info="", bool=True):

    # Purple, Gray
    colors = [(214, 99, 247), (173, 169, 181), (215, 214, 217)]

    message = termcolor.colored("Debug", colors[0]) + " : " + termcolor.colored(f"[{text}]", colors[1])

    if not bool:
        return
    
    if info:
        message += " " + termcolor.colored(f"[{info}]", colors[2])

    print(message)

# Displays info
def print_info(text="", *, info=""):

    # Green, Blue
    colors = [(46, 194, 62), (122, 153, 230), (164, 192, 230)]

    message = termcolor.colored("Info", colors[0]) + " : " + termcolor.colored(f"[{text}]", colors[1])
    
    if info:
        message += " " + termcolor.colored(f"[{info}]", colors[2])

    print(message)
    
# Show a warning
def print_warning(text="", *, info="", safe=False):
    type = 'Warning'

    # Yellow, Orange
    colors = [(245, 234, 11), (252, 218, 132), (255, 232, 174)]

    message = f"{type}" + " : " + f"[{text}]"
    if info:
        message += " " + f"[{info}]"

    if not safe:
        message = termcolor.colored(f"{type}", colors[0]) + " : " + termcolor.colored(f"[{text}]", colors[1])
        if info:
            message += " " + termcolor.colored(f"[{info}]", colors[2])

    print(message)

# Simple spacing
def print_spacing(*, length=random.randint(0,100), new_line=True):
    if new_line:
        print()
    
    print("#" + "=" * length + "#")