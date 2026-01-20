# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['email_fraud_detect_gui.py'],
    pathex=[],
    binaries=[],
    datas=[('spam_model.joblib', '.')],
    hiddenimports=['sklearn', 'sklearn.feature_extraction.text', 'sklearn.linear_model', 'sklearn.ensemble'],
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
    name='email_fraud_detect_gui',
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
    icon=['logo.ico'],
)
