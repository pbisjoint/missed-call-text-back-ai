s=open('JUNO_V3.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# emoji or accented names must never crash the console
sub("""HERE=Path(__file__).resolve().parent;""","""for _s in (sys.stdout,sys.stderr):
    try:_s.reconfigure(errors='replace')
    except (AttributeError,ValueError):pass
HERE=Path(__file__).resolve().parent;""")
# the 10 GiB install space is only needed while something is still to install
sub("""    require(free>=10*1024**3,'Less than 10 GiB free; source verified, runtime setup safely stopped.')""",
"""    installed=all((ROOT/x/'Scripts'/'python.exe').is_file() for x in ('ChannelWork/shorts/shorts_export/venv','ChannelWork/shorts/shorts_export/venv_tts','_runtime/edit312'))
    need=(2 if installed else 10)*1024**3
    require(free>=need,'Less than %d GiB free; source verified, runtime setup safely stopped.'%(need//1024**3))""")
# a second double-click must not install or render on top of the first
sub("""def doctor():""","""def only_one():
    ROOT.mkdir(parents=True,exist_ok=True);f=(ROOT/'controller.lock').open('a+')
    try:
        if sys.platform=='win32':
            import msvcrt;f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl;fcntl.flock(f.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
    except OSError:
        f.close();raise RuntimeError('The controller is already open. Use that window; close it first to restart.')
    return f
def doctor():""")
sub("""    ROOT.mkdir(parents=True,exist_ok=True);log('Juno local controller starting.""","""    lock_file=only_one();log('Juno local controller starting.""")
# only the scene changed: keep the finished voice
sub("""    if st.get('key')!=key:""","""    old=st.get('key') or {}
    if st.get('pre') and old!=key and old.get('script_sha')==key.get('script_sha') and key.get('script_sha'):
        set_aside(frames);set_aside(out);run_owner([lane,'cycle',name,'plan'],env)
        st={'key':key,'pre':True};log('Only the scene changed: voice kept.')
        (jf).write_text(json.dumps(st),encoding='utf-8')
    if st.get('key')!=key:""")
open('JUNO_V4.py','w',encoding='utf-8',newline='\n').write(s)
