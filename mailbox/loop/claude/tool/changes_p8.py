s=open('JUNO_V7.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# restarts skip the slow proofs (voice synthesis, test render) when nothing changed since they passed
sub("""    blocks={}
    try:""","""    blocks={}
    stamp_file=ROOT/'SETUP_PROVEN.json'
    fingerprint=hashlib.sha256((DATA_SHA+str(ARCHIVE_BYTES)+sys.version).encode()).hexdigest()
    proven=load_json(stamp_file,{}).get('fingerprint')==fingerprint and (ROOT/'_checks').is_dir() and '--full-check' not in sys.argv
    if proven:log('Setup was proven before and nothing changed: skipping the slow voice and render tests (--full-check repeats them).')
    try:""")
sub("""        run([runtime['tts'],TOOLS/'voice_acceptance.py',ROOT],env)
        run([runtime['tts'],TOOLS/'whisper_acceptance.py',TOOLS/'WHISPER_MODEL_PLAN.json',ROOT],env)""","""        if not proven:
            run([runtime['tts'],TOOLS/'voice_acceptance.py',ROOT],env)
            run([runtime['tts'],TOOLS/'whisper_acceptance.py',TOOLS/'WHISPER_MODEL_PLAN.json',ROOT],env)""")
sub("""    st=run([runtime['render'],X/'tools'/'selftest.py'],env,check=False,cwd=X)
    if st.returncode:blocks['selftest']='Shorts selftest failed; see log'""","""    if not proven:
        st=run([runtime['render'],X/'tools'/'selftest.py'],env,check=False,cwd=X)
        if st.returncode:blocks['selftest']='Shorts selftest failed; see log'""")
sub("""    (ROOT/'LANE_BLOCKS.json').write_text(json.dumps(blocks,indent=2),encoding='utf-8')
""","""    (ROOT/'LANE_BLOCKS.json').write_text(json.dumps(blocks,indent=2),encoding='utf-8')
    if not blocks:write_exact(stamp_file,json.dumps({'fingerprint':fingerprint}).encode())
""")
# log cannot grow without limit
sub("""    lock_file=only_one();""","""    lock_file=only_one()
    if LOG.is_file() and LOG.stat().st_size>20*1024**2:LOG.replace(LOG.with_name('NATIVE_BOOTSTRAP_LOG.previous.txt'))
    """)
# clear message when the command queue is full
sub("""                        jobs.put_nowait(job);state['queue'].append(job)""","""                        require(not jobs.full(),'16 commands are already waiting; let some finish.')
                        jobs.put_nowait(job);state['queue'].append(job)""")
open('JUNO_V8.py','w',encoding='utf-8',newline='\n').write(s)
launch=r'''@echo off
rem Double-click to start. No admin rights needed; nothing is installed system-wide.
setlocal
cd /d "%~dp0"
set "PY=%~dp0..\03_WORK\JUNO_NATIVE_RUNTIME_26DEC\_runtime\uv_launcher\Scripts\python.exe"
if exist "%PY%" "%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
for /d %%D in ("%~dp0..\03_WORK\JUNO_NATIVE_RUNTIME_26DEC\_runtime\python\cpython-3.13*") do set "PY=%%D\python.exe"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
for /d %%D in ("%APPDATA%\uv\python\cpython-3.13*" "%LOCALAPPDATA%\Programs\Python\Python31*") do set "PY=%%D\python.exe"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
set "PY=python"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
echo No Python 3.11 or newer was found. Nothing was changed.
pause
exit /b 1
:run
"%PY%" "%~dp0JUNO_V8.py" %*
if errorlevel 1 echo It stopped with a problem. The lines above say why; starting it again resumes.
pause
'''
open('START_JUNO.cmd','w',newline='\r\n').write(launch)
