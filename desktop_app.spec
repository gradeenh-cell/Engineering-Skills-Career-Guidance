# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_submodules, collect_all

st_datas, st_binaries, st_hiddenimports = collect_all('streamlit')

a = Analysis(
    ['desktop_app.py'],
    pathex=['.'],
    binaries=[] + st_binaries,
    datas=[
        ('app.py', '.'),
        ('run_streamlit.py', '.'),
        ('style.css', '.'),
        ('desktop_style.css', '.'),
        ('engineering_background.png', '.'),
        ('NotoNaskhArabic-Regular.ttf', '.'),
        ('assets', 'assets'),
        ('Templates', 'Templates'),
        ('jobs', 'jobs'),
        ('questions', 'questions'),
        ('development_plans', 'development_plans'),
        ('career_development_plans', 'career_development_plans'),
    ] + st_datas,
    hiddenimports=[
        'streamlit',
        'streamlit.web.cli',
        'streamlit.runtime.scriptrunner.magic_commands',
        'jobs',
        'questions',
        'utils',
        'pdf_generator',
        'job_search',
        'career_plan_loader',
        'development_plan_loader',
        'development_plan_pdf',
        'development_plans',
        'development_plans.automotive',
        'development_plans.electrical',
        'development_plans.mechanical',
        'skill_loader',
        'question_selector',
    ] + st_hiddenimports + collect_submodules('jobs') + collect_submodules('questions') + collect_submodules('development_plans'),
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
    [],
    exclude_binaries=True,
    name='desktop_app',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='app_icon.ico',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='desktop_app',
)