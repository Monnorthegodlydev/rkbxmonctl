import pystray 
import mons
import mmt
import gpv
import dotenv
import ctypes
import os
import nircmd
import psutil
import win32gui # pyright: ignore[reportMissingModuleSource]
import win32process # pyright: ignore[reportMissingModuleSource]
import win32con # pyright: ignore[reportMissingModuleSource]
import regex as re
from time import sleep, monotonic
from PIL import Image, ImageDraw

mmt.setup("./assets/MultiMonitorTool.exe")
gpv.setup("./assets/GUIPropView.exe")
nircmd.setup("./assets/nircmd.exe")
ENV_PATH = ".env"
enabled_mon = ""
chosen_mode = "2"
settings = ""
running = True
display_on = False
prog_name = ""
prog_path = ""

'''
CLAUDE PLS SAVE ME PLS
'''

def wait_for_main_window(exe_name, timeout=60.0):
    exe_name = exe_name.lower()
    end = monotonic() + timeout
    while monotonic() < end:
        hits = []
        def cb(hwnd, _):
            if not win32gui.IsWindowVisible(hwnd) or not win32gui.GetWindowText(hwnd):
                return True
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            try:
                if psutil.Process(pid).name().lower() != exe_name:
                    return True
            except psutil.Error:
                return True
            l, t, r, b = win32gui.GetWindowRect(hwnd)
            if (r - l) > 600 and (b - t) > 400:      # skips splash/tiny windows
                hits.append(hwnd)
            return True
        win32gui.EnumWindows(cb, None)
        if hits:
            sleep(2)                                  # let it finish loading and settle
            return hits[0]
        sleep(0.5)
    return None

'''No more claude'''

def quite():
    global enabled_mon
    global running
    global chosen_mode
    dotenv.set_key(ENV_PATH, "SEL_MON", enabled_mon)
    dotenv.set_key(ENV_PATH, 'SEL_MODE', chosen_mode)
    icon.stop()
    running = False

def refresh():
    mmt.create_csv()

def monsel(name):
    def handler(icon, item):
        global enabled_mon
        global stati
        for key in stati:
            stati[key] = ""
        stati[name] = " ✅"
        if not display_on:
            mmt.disable(mons.get_mons()[name])
            mmt.enable(mons.get_mons()[enabled_mon])
        else:
            ctypes.windll.user32.MessageBoxW(0, "Cannot switch monitors while in session", "Alert", 0)
        enabled_mon = name
    return handler

def choose_exit(act):
    def handler(icon, item):
        global chosen_mode
        global stati1
        for key in stati1:
            stati1[key] = ""
        stati1[act] = " ✅"
        chosen_mode = act
    return handler

def on():
    global display_on
    global prog_name
    global prog_path
    display_on = True

    mmt.enable(mons.get_mons()[enabled_mon])
    os.startfile(prog_path)
    prog = wait_for_main_window(prog_name, 30.0)
    if prog == None:
        ctypes.windll.user32.MessageBoxW(0, "DJ program was not detected before timeout!", "Error", 0)
        off()
        display_on = False
    else:
        # debugy
        print("########################################################################")
        print("target:", repr(mons.get_mons()[enabled_mon]), "| prog:", repr(prog_name))
        print("########################################################################")
        dev = mons.get_mons()[enabled_mon]

        win32gui.ShowWindow(prog, win32con.SW_RESTORE)   # un-maximize first
        sleep(0.5)
        mmt.move_prg(prog_name, dev)
        sleep(1)
        win32gui.ShowWindow(prog, win32con.SW_MAXIMIZE)  # re-maximize; it maximizes on whatever monitor it's now on

def off():
    global display_on
    global prog_name
    display_on = False

    print(chosen_mode)
    if chosen_mode == "1":
        gpv.killprog(prog_name)
    else:
        mmt.move_all(mons.get_mons()[enabled_mon], "Primary")

    mmt.disable(mons.get_mons()[enabled_mon])

def toggle():
    print(display_on)
    if display_on:
        off()
    else:
        on()

# csv
mmt.create_csv()

# build status
stati = mons.get_mons()
for key in stati:
    stati[key] = ""

stati1 = {"1": "", "2": " ✅"}

def build_menu():
    yield pystray.MenuItem("Rekordbox Monitor Controller", lambda: None)
    yield pystray.Menu.SEPARATOR
    yield pystray.MenuItem("Toggle Monitor", toggle, default=True)
    yield pystray.Menu.SEPARATOR
    for name in mons.get_mons():
        yield pystray.MenuItem(name + stati[name], monsel(name), enabled=True if name != enabled_mon else False)
    yield pystray.Menu.SEPARATOR
    yield pystray.MenuItem("Refresh", refresh)
    yield pystray.MenuItem("On stop session", pystray.Menu(pystray.MenuItem("Exit (with or without saving)" + stati1["1"], choose_exit("1")), pystray.MenuItem("Move to primary" + stati1["2"], choose_exit("2"))))
    yield pystray.Menu.SEPARATOR
    yield pystray.MenuItem("Quit", quite)

mmt.create_csv()
# load config
settings = dotenv.dotenv_values(ENV_PATH)
enabled_mon = settings.get("SEL_MON")
stati[enabled_mon] = " ✅"

prog_path = settings.get("DJ_PROG_PATH")
prog_matches = re.search(r"[^/\\]+$", prog_path)
print(prog_path)
if prog_matches:
    prog_name = prog_matches.group()
    print(prog_name)
else:
    ctypes.windll.user32.MessageBoxW(0, "DJ_PROG_PATH Variable: Invalid Format", "Fatal Error", 0)
    exit(1)

chosen_mode = settings.get('SEL_MODE')
stati1["1"] = ""
stati1["2"] = ""
stati1[chosen_mode] = " ✅"

#icon
menu = pystray.Menu(build_menu)
icon = pystray.Icon("rkbxmonctl", Image.open("assets/monitor_icon_64.png"), "Rekordbox Monitor Controller", menu)
icon.run_detached()

while running:
    sleep(1)

exit(0)