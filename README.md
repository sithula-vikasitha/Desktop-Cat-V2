# Desktop Cat

Pixel cat that lives on your Windows desktop (always on top, transparent, never steals focus).

## Files
| File | What it does |
|---|---|
| `1. Start Cat.bat` | start the cat (installs Python automatically the first time if there is no CatPet.exe) |
| `2. Stop Cat.bat` | close the cat |
| `3. Add to Startup.bat` | cat starts with Windows |
| `4. Remove from Startup.bat` | undo that |
| `Build EXE (seller only).bat` | makes a minimal `Customer_Package/` with `setup.exe` - customers need no Python |

## Selling
Run `Build EXE (seller only).bat` once on your PC, zip the `Customer_Package` folder, send that to customers. The package contains only `setup.exe` and its customer guide; the Start Menu gets an uninstall shortcut during installation.

## Options (cat_pet.py)
`--floor-only` keeps autonomous roaming on the taskbar; mouse chase/follow can still leave the floor to reach the cursor. `--zoom=2` bigger. `extract_sprites.py --scale 0.8` rebuilds frames (needs pillow numpy scipy).

`--fps=120` (only with `--no-vsync`) custom frame rate, `--no-vsync` use timer instead of monitor-refresh sync.

## Smooth-motion features
Vsync-locked movement, velocity-based turning/braking, skid stop, walk/run bob, landing squash bounce, eased sleep breathing, blinking effects.

## v2 - what's new
* **Cleaner sprites**: broken frames fixed (holes in belly/legs, floor-shadow strips, the glitchy crouch frame). `clean_frames.py frames` re-runs the cleanup.
* **Mouse tracking**: she reacts to a busy cursor immediately (no waiting for the current activity to end), works on every monitor, never freezes on unreachable cursor spots.
* **Startup toggle**: right-click the cat and choose *Start with Windows* to add or remove a Startup shortcut.
* **Right-click menu**: *Follow my mouse (best friend)* = always stays near the cursor and watches you. *Climb on windows* = jumps on top of your windows, rides them when you drag them, falls when you close them.
* Napping cat wakes only for a very close, busy cursor; she is sleepier at night; settings are remembered (`%APPDATA%\\DesktopCat\\settings.json`), errors go to `error.log` there instead of crashing.

* **Sleep on the taskbar (until woken)** in the right-click menu: she goes down to the taskbar edge and sleeps until you click her or untick it. You can still drag her anywhere along the taskbar; she keeps sleeping where you drop her.
* **Drag-to-place**: after dragging the cat, she stays at the dropped position instead of wandering back to the taskbar. Enable *Follow my mouse (best friend)* to have her track the cursor continuously; disabling it leaves her parked where she is.
* **Sleep options**: *Sleep here (until woken)* sleeps at her current screen position; *Sleep on the taskbar (until woken)* first moves her to the taskbar. Click her or untick the selected option to wake her.
