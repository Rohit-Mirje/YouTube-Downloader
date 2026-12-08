# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files

project_dir = Path(SPECPATH)
build_assets = project_dir / "build_assets"

binaries = []
for exe_name in ("ffmpeg.exe", "ffprobe.exe", "qjs.exe"):
    exe_path = build_assets / exe_name
    if exe_path.is_file():
        binaries.append((str(exe_path), "."))

datas = []
datas += collect_data_files("customtkinter")
datas += collect_data_files("yt_dlp_ejs", includes=["**/*.js"])

icon_path = project_dir / "assets" / "app_icon.ico"
if icon_path.is_file():
    datas.append((str(icon_path), "assets"))

a = Analysis(
    [str(project_dir / "youtube_downloader.py")],
    pathex=[str(project_dir)],
    binaries=binaries,
    datas=datas,
    hiddenimports=["PIL._tkinter_finder"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="YouTubeDownloader",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(icon_path) if icon_path.is_file() else None,
)
