# Rekordbox Monitor Controller

A small Windows tray app that turns a dedicated DJ monitor on only when you need it.

Click the tray icon and it enables your chosen monitor, launches Rekordbox, waits for the window, moves it onto that monitor and maximises it. Click again and it clears the monitor and switches it back off, so the screen isn't sitting there as a stray extra desktop where windows wander onto it.

## Features

- **One-click toggle** from the system tray (left-click the icon, or use the menu)
- **Choose which monitor** is the DJ monitor from a list in the tray menu
- **Launches Rekordbox for you** and moves it to the DJ monitor once its window is ready
- **Two ways to end a session**
  - *Exit* - close the apps on the DJ monitor
  - *Move to primary* - move everything on the DJ monitor back to your primary screen
- **Remembers your monitor choice** between runs
- **Refresh** the monitor list if you plug something in

## Requirements

- Windows 10 or 11
- Python 3.12 (other recent 3.x versions should work)
- The Python packages listed below
- Three small utilities from NirSoft (see [Get the NirSoft tools](#get-the-nirsoft-tools))

```
pip install pystray pillow python-dotenv psutil pywin32 regex
```

## Get the NirSoft tools

This project **does not include** the NirSoft programs. They are freeware by NirSoft and are not covered by this project's license, so you need to download them yourself and place the `.exe` files in the `assets/` folder:

| Tool | Used for | Download |
| --- | --- | --- |
| **MultiMonitorTool** | Enabling/disabling monitors and moving windows between them | https://www.nirsoft.net/utils/multi_monitor_tool.html |
| **GUIPropView** | Closing the windows on the DJ monitor | https://www.nirsoft.net/utils/gui_prop_view.html |
| **NirCmd** | Maximising the Rekordbox window | https://www.nirsoft.net/utils/nircmd.html |

Steps:

1. Download each zip from its NirSoft page.
2. Extract it and copy the `.exe` into this project's `assets/` folder.
3. Make sure the filenames match exactly: `MultiMonitorTool.exe`, `GUIPropView.exe`, `nircmd.exe`.

Your folder should end up like this:

```
rkbxmonctl/
├── main.py
├── mmt.py
├── gpv.py
├── nircmd.py
├── mons.py
├── .env
└── assets/
    ├── monitor_icon_64.png
    ├── MultiMonitorTool.exe
    ├── GUIPropView.exe
    └── nircmd.exe
```

NirSoft's terms allow free redistribution only if the package is unmodified and not sold or bundled into a commercial product. That's why they aren't included here. Check the License section on each tool's page for the current terms.

## Configuration

Create a `.env` file in the project folder (copy `.env.example` if there is one):

```
SEL_MON=\\.\DISPLAY1
DJ_PROG_PATH=C:\Program Files\rekordbox\rekordbox 7.x.x\rekordbox.exe
```

| Setting | Meaning |
| --- | --- |
| `SEL_MON` | The Windows device name of the DJ monitor, e.g. `\\.\DISPLAY1`. You can also change it later from the tray menu, and your choice is saved when you quit. |
| `DJ_PROG_PATH` | Full path to the DJ program's `.exe`. The filename part is used to find its process. |

To find your monitor names, run this from the `assets` folder and look at the `Name` column:

```
.\MultiMonitorTool.exe /stext monitors.txt
```

## Usage

```
python main.py
```

A tray icon appears. Right-click it for the menu:

- **Toggle Monitor** - start or end a DJ session (also the default left-click action)
- **Monitor list** - pick the DJ monitor (a tick shows the current one). Locked while a session is running.
- **Refresh** - re-scan the connected monitors
- **On stop session** - choose between *Exit* and *Move to primary*
- **Quit** - save your settings and exit

## How it works

When you **start** a session, the app:

1. Enables the chosen monitor
2. Launches Rekordbox
3. Waits for the Rekordbox window to appear
4. Moves the window to the DJ monitor and maximises it

When you **stop** a session, the app clears or moves the windows on that monitor (depending on your setting) and then disables the monitor.

Windows won't move a maximised window to another monitor, so the window is restored first, moved, and then maximised again.

## Troubleshooting

- **Rekordbox opens but doesn't move.** Make sure the DJ monitor is enabled and `SEL_MON` matches a `Name` from the `/stext` output above. If Rekordbox runs as administrator, run this app as administrator too, otherwise Windows blocks it from moving the window.
- **A window ends up on the wrong monitor.** Use *Refresh* in the tray menu. Windows can renumber `\\.\DISPLAYn` names when monitors are enabled or disabled.
- **Unsaved work.** Ending a session in *Exit* mode asks apps on the DJ monitor to close. They may show a "save changes?" prompt. Stopping a session can lose unsaved work if you ignore it.

## License

The code in this repository is released under the MIT License (see `LICENSE`). The NirSoft utilities are separate freeware by their author, are not part of this repository, and are not covered by that license.
