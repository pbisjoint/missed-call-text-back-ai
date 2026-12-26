import sys
s=open('ctl.txt',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a));s=s.replace(a,b)
# 1 executables are found on the CHILD path (Windows searched the parent's)
sub("""def run(args,env=None,check=True,cwd=None):
    try:
""","""def resolve_exe(name,env=None):
    name=str(name)
    if os.path.dirname(name):return name
    path=next((v for k,v in (env or os.environ).items() if k.upper()=='PATH'),None)
    return shutil.which(name,path=path) or name
def run(args,env=None,check=True,cwd=None):
    try:
        args=[resolve_exe(args[0],env),*args[1:]]
""")
sub("""    env['PATH']=str(d)+os.pathsep+oldpath
def main():""","""    env['PATH']=str(d)+os.pathsep+oldpath
    if str(d) not in os.environ.get('PATH',''):os.environ['PATH']=str(d)+os.pathsep+os.environ.get('PATH','')
def main():""")
# a broken download no longer blocks every later start
sub("""        require(not temp.exists(),'Partial FFmpeg download retained; use a fresh native work folder or inspect the partial.')
""","""        if temp.exists():temp.rename(d/('ffmpeg.part.bad-'+str(os.getpid())+'-'+str(temp.stat().st_mtime_ns)))
""")
# 2 voice problems only block the lanes that speak
a=s.index("    run([runtime['tts'],'-c','import torch,chatterbox");b=s.index("    run([sys.executable,TOOLS/'native_bindings.py'")
voice=s[a:b]
s=s[:a]+"    blocks={}\n    try:\n"+''.join('    '+l+'\n' for l in voice.rstrip('\n').split('\n'))+"""    except Exception as e:
        blocks['voice']=str(e);log('VOICE BLOCKED (edit lane still works): '+str(e))
"""+s[b:]
sub("""        args=[uv,'pip','sync'""","""        args=[uv,'pip','sync'""")
# 3 selftest runs from the engine folder and only blocks the Shorts lanes
sub("""    run([runtime['render'],X/'tools'/'selftest.py'],env)
""","""    st=run([runtime['render'],X/'tools'/'selftest.py'],env,check=False,cwd=X)
    if st.returncode:blocks['selftest']='Shorts selftest failed; see log'
    (ROOT/'LANE_BLOCKS.json').write_text(json.dumps(blocks,indent=2),encoding='utf-8')
""")
sub("""'internal_selftest':'PASS',""","""'internal_selftest':'FAIL' if 'selftest' in blocks else 'PASS','blocks':blocks,""")
# 4 use every core
sub("selected=ids[:max(1,len(ids)//2)];mask","selected=ids;mask")
sub("'inherited process affinity; no RAM or GPU cap'","'all logical cores; no CPU, RAM or GPU cap'")
# 5 disk gate that fitted no run on this PC
sub("require(f>=20*1024**3 if lane in ('ashen','shoebilly') else f>=2*1024**3,'Production disk-space gate not met.')",
    "need=(6 if lane in ('ashen','shoebilly') else 2)*1024**3;require(f>=need,'Not enough free disk: %.1f GiB free, %d needed.'%(f/1024**3,need//1024**3))")
# 6 resume instead of remake
a=s.index("def full_short(lane,name,env):");b=s.index("def command_execute(a,state):")
s=s[:a]+'''def png_ok(p):
    with p.open('rb') as f:
        if f.read(8)!=b'\\x89PNG\\r\\n\\x1a\\n':return False
        f.seek(0,2)
        if f.tell()<20:return False
        f.seek(-8,2);return f.read(4)==b'IEND'
def set_aside(p):
    if p.exists():
        q=p.with_name(p.name+'.old-'+datetime.datetime.now().strftime('%Y%m%dT%H%M%S%f'));p.rename(q);log('Kept earlier partial output as '+q.name)
def full_short(lane,name,env):
    require_read(lane);verify_pair(name);check_storage(lane)
    bp=ROOT/'LANE_BLOCKS.json';blocks=json.loads(bp.read_text(encoding='utf-8')) if bp.is_file() else {}
    require(not blocks,'Fix these first: '+'; '.join(blocks.values()))
    jobs=ROOT/'JOB_STATE';jobs.mkdir(exist_ok=True);jf=jobs/f'{lane}_{name}.json';key=source_hashes(name)
    st=json.loads(jf.read_text(encoding='utf-8')) if jf.is_file() else {}
    vo=X/f'{name}_vo';frames=X/f'{name}_frames';out=X/f'{name}_final.mp4'
    if st.get('key')!=key:
        require(st or not (vo.exists() or frames.exists() or out.exists()),'Outputs of this name exist from before this tool. Choose a new name.')
        for p in (vo,frames,out,X/'shorts_out'/f'{name}_final.mp4'):set_aside(p)
        st={'key':key}
    def mark(k,v=True):
        st[k]=v;tmp=jf.with_suffix('.tmp');tmp.write_text(json.dumps(st),encoding='utf-8');os.replace(tmp,jf)
    if st.get('done') and out.is_file() and sha(out)==st['done']:log('Already finished: '+str(out));return
    mark('started')
    if st.get('pre'):log('Resume: voice and planning already done.')
    else:set_aside(vo);run_owner([lane,'cycle',name,'all-pre'],env);mark('pre')
    frames.mkdir(exist_ok=True)
    for p in frames.glob('*.png'):
        if not png_ok(p):set_aside(p)
    check_storage(lane);scene=X/'scripts'/f'short_{name}.py';verify_pair(name)
    run([RENDER,'-I',scene,'anim',frames,'540','960','4'],{**env,'VO_DIR':str(vo),'ZS_CACHE':str(X/'assets')},cwd=X)
    meta=X/'out'/f's{name}_meta.json';require(meta.is_file(),'No scene metadata.')
    m=json.loads(meta.read_text(encoding='utf-8'));expected=max(int(v[1]) for v in m['shots'].values())
    ids=sorted(int(p.stem[2:]) for p in frames.glob('f_*.png') if re.fullmatch(r'f_[0-9]+',p.stem) and png_ok(p))
    require(ids==list(range(expected)) or ids==list(range(1,expected+1)),'Frames missing: %d of %d. Run the same command again to resume.'%(len(ids),expected))
    set_aside(out);run_owner([lane,'cycle',name,'finish'],env)
    require(out.is_file() and out.stat().st_size>0,'No gate-passed export.')
    mark('done',sha(out));log('INTERNAL EXPORT READY FOR FULL VISUAL QA: '+str(out)+' SHA256 '+st['done']+'; not delivered or published.')
'''+s[b:]
# 7 edit: repair command, per-job footage, owner flags
sub("""    if len(a)==3 and a[0]=='edit' and a[1] in ('setup','go'):return a[0],a[1],slug(a[2])
""","""    if len(a)==3 and a[0]=='edit' and a[1] in ('setup','go','fix'):return a[0],a[1],slug(a[2])
    if len(a)>3 and a[0]=='edit' and a[1]=='go':
        flags=a[3:];i=0
        while i<len(flags):
            if flags[i]=='--new-plan':i+=1;continue
            require(flags[i] in ('--song','--watermark','--chorus') and i+1<len(flags) and re.fullmatch(r'[A-Za-z0-9_. ()\\[\\]-]{1,120}',flags[i+1]) and not flags[i+1].startswith('-'),'Allowed: --song NAME, --watermark NAME, --chorus SECONDS, --new-plan')
            i+=2
        return (a[0],a[1],slug(a[2]),*flags)
""")
sub("""            footage=JUNO/'Footage';music=JUNO/'Music'
""","""            own=JUNO/'Jobs'/name
            footage=own/'Footage' if (own/'Footage').is_dir() else JUNO/'Footage';music=own/'Music' if (own/'Music').is_dir() else JUNO/'Music'
            log('Edit sources: '+str(footage)+' | '+str(music))
""")
sub("""        else:run_owner(['edit','go'],env,interp=EDIT);log(""","""        elif a[1]=='fix':run_owner(['edit','fix','.'],env,interp=EDIT)
        else:
            flags=list(a[3:])
            if flags and '--watermark' not in flags:flags+=['--watermark','meowzzz']
            run_owner(['edit','go',*flags],env,interp=EDIT);log(""")
# 8 no sleep, no click-to-freeze, one report of every problem
sub("""def serve():""","""def keep_awake(on):
    if os.name=='nt':ctypes.WinDLL('kernel32').SetThreadExecutionState(0x80000001 if on else 0x80000000)
def no_click_freeze():
    if os.name!='nt':return
    k=ctypes.WinDLL('kernel32');k.GetStdHandle.restype=wintypes.HANDLE;h=k.GetStdHandle(-10);m=wintypes.DWORD()
    k.GetConsoleMode.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.SetConsoleMode.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    if k.GetConsoleMode(h,ctypes.byref(m)):k.SetConsoleMode(h,(m.value&~0x40)|0x80)
def doctor():
    bad=[]
    def c(ok,why):
        log(('OK   ' if ok else 'FAIL ')+why)
        if not ok:bad.append(why)
    c(os.name=='nt' and platform.machine().upper() in ('AMD64','X86_64'),'Windows x64')
    c(ARCHIVE.is_file() and ARCHIVE.stat().st_size==ARCHIVE_BYTES,'Owner master archive at '+str(ARCHIVE))
    free=shutil.disk_usage(ROOT if ROOT.exists() else HERE).free;c(free>=10*1024**3,'%.1f GiB free (10 needed to start)'%(free/1024**3))
    m=mem_status();c(not m or m['available_bytes']>=1.5*1024**3,'RAM free %.1f GiB (close other programs if under 1.5)'%(m.get('available_bytes',0)/1024**3) if m else 'RAM')
    c((JUNO/'Footage').is_dir(),'Footage folder');c((JUNO/'Music').is_dir(),'Music folder')
    c(len(str(ROOT))<120,'Folder path short enough for Windows (%d characters)'%len(str(ROOT)))
    log('DOCTOR: '+('all clear' if not bad else str(len(bad))+' problem(s) listed above'))
    return bad
def serve():""")
sub("""    token=secrets.token_urlsafe(32);csrf""","""    no_click_freeze();doctor()
    token=secrets.token_urlsafe(32);csrf""")
sub("""            try:log('JOB '+j['id']""","""            keep_awake(True)
            try:log('JOB '+j['id']""")
sub("""            with lock:
                receipt={**j,**result""","""            keep_awake(False)
            with lock:
                receipt={**j,**result""")
sub("""        if '--check-only' in sys.argv:sys.exit(main())""","""        if '--doctor' in sys.argv:sys.exit(1 if doctor() else 0)
        if '--check-only' in sys.argv:sys.exit(main())""")
open('JUNO_V2.py','w',encoding='utf-8',newline='\n').write(s)
