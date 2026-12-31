import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox


def resource_path(*parts):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, *parts)


def ps_quote(value):
    return "'" + value.replace("'", "''") + "'"


def create_shortcuts(install_dir, icon_path):
    exe_path = os.path.join(install_dir, "CatPet.exe")
    script = (
        "$ErrorActionPreference='Stop'; "
        "$ws=New-Object -ComObject WScript.Shell; "
        "$desktop=[Environment]::GetFolderPath('Desktop'); "
        "$startMenu=[Environment]::GetFolderPath('Programs'); "
        "$dirs=@($desktop,$startMenu); "
        "foreach($dir in $dirs) { "
        "$sc=$ws.CreateShortcut((Join-Path $dir 'Desktop Cat.lnk')); "
        f"$sc.TargetPath={ps_quote(exe_path)}; "
        f"$sc.WorkingDirectory={ps_quote(install_dir)}; "
        f"$sc.IconLocation={ps_quote(icon_path)}; "
        "$sc.Save() }; "
        "$uninstall=$ws.CreateShortcut((Join-Path $startMenu 'Desktop Cat Uninstall.lnk')); "
        f"$uninstall.TargetPath={ps_quote(os.path.join(install_dir, 'Uninstall_DesktopCat.bat'))}; "
        f"$uninstall.WorkingDirectory={ps_quote(install_dir)}; "
        f"$uninstall.IconLocation={ps_quote(icon_path)}; "
        "$uninstall.Save()"
    )
    subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
        check=True,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def install(root):
    if not messagebox.askyesno("Install Desktop Cat", "Install Desktop Cat on this PC?", parent=root):
        return

    source_dir = resource_path("payload")
    install_dir = os.path.join(
        os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
        "Programs",
        "DesktopCat",
    )
    try:
        os.makedirs(install_dir, exist_ok=True)
        for filename in ("CatPet.exe", "cat_icon.ico", "Uninstall_DesktopCat.bat"):
            source = os.path.join(source_dir, filename)
            if not os.path.isfile(source):
                raise FileNotFoundError(f"Installer payload is missing {filename}")
            shutil.copy2(source, os.path.join(install_dir, filename))

        icon_path = os.path.join(install_dir, "cat_icon.ico")
        create_shortcuts(install_dir, icon_path)
        subprocess.Popen(
            [os.path.join(install_dir, "CatPet.exe")],
            cwd=install_dir,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        messagebox.showerror(
            "Installation failed",
            f"Desktop Cat could not be installed.\n\n{exc}",
            parent=root,
        )
        return

    messagebox.showinfo(
        "Desktop Cat installed",
        f"Desktop Cat is installed in:\n{install_dir}\n\nShortcuts were added to Desktop and Start Menu.",
        parent=root,
    )
    root.destroy()


def main():
    root = tk.Tk()
    root.title("Desktop Cat Setup")
    root.resizable(False, False)
    root.geometry("340x140")
    try:
        root.iconbitmap(resource_path("payload", "cat_icon.ico"))
    except tk.TclError:
        pass

    tk.Label(root, text="Desktop Cat Setup", font=("Segoe UI", 15, "bold")).pack(pady=(22, 16))
    buttons = tk.Frame(root)
    buttons.pack()
    tk.Button(buttons, text="Install", width=12, command=lambda: install(root)).pack(side="left", padx=8)
    tk.Button(buttons, text="Cancel", width=12, command=root.destroy).pack(side="left", padx=8)
    root.mainloop()


if __name__ == "__main__":
    main()
