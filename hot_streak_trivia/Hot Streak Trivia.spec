# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['hot_streak_trivia.py'],
    pathex=[],
    binaries=[],
    datas=[('hot_streak_trivia/_sound files', 'hot_streak_trivia/_sound files'), ('hot_streak_trivia/_images', 'hot_streak_trivia/_images'), ('hot_streak_trivia/_fonts', 'hot_streak_trivia/_fonts')],
    hiddenimports=[],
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
    name='Hot Streak Trivia',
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
)
