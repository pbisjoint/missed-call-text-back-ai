s=open('JUNO_V5.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# 1 half-written files of our own are replaced, never a permanent block
sub("""    p.parent.mkdir(parents=True,exist_ok=True)
    if p.is_file():require(p.read_bytes()==b,'Existing different file preserved: '+str(p))
    else:
        with p.open('xb') as f:f.write(b)""","""    p.parent.mkdir(parents=True,exist_ok=True)
    if p.is_file():
        if p.read_bytes()==b:return
        p.rename(p.with_name(p.name+'.old-%d'%time.time_ns()))
    tmp=p.with_name(p.name+'.new-%d'%os.getpid())
    with tmp.open('wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
    os.replace(tmp,p)""")
sub("import base64, hashlib, io, json, os, pathlib, platform, shutil, subprocess, sys, tempfile,","import base64, hashlib, io, json, os, pathlib, platform, shutil, subprocess, sys, time,")
# 2 network and antivirus hiccups are retried
sub("""def extract_data():""","""def again(fn,what,tries=3,wait=5):
    for i in range(tries):
        try:return fn()
        except Exception as e:
            if i==tries-1:raise
            log('%s failed (%s); trying again %d of %d'%(what,e,i+2,tries));time.sleep(wait*(i+1))
def healthy_venv(d):
    cfg=d/'pyvenv.cfg';exe=d/'Scripts'/'python.exe'
    if d.exists() and not (cfg.is_file() and cfg.stat().st_size and exe.is_file() and exe.stat().st_size):
        d.rename(d.with_name(d.name+'.broken-%d'%time.time_ns()));log('Set aside a half-made environment: '+d.name)
    return exe.is_file()
def extract_data():""")
sub("""    if not zpath.exists():""","""    if zpath.exists() and sha(zpath)!=FFMPEG_SHA:zpath.rename(d/('ffmpeg.zip.bad-%d'%time.time_ns()))
    if not zpath.exists():""")
sub("""        with urllib.request.urlopen(FFMPEG_URL,timeout=60) as src,temp.open('xb') as dst:shutil.copyfileobj(src,dst,1024*1024)
        require(sha(temp)==FFMPEG_SHA,'FFmpeg archive SHA mismatch; partial retained')""",
"""        def get():
            with urllib.request.urlopen(FFMPEG_URL,timeout=60) as src,temp.open('wb') as dst:shutil.copyfileobj(src,dst,1024*1024)
            require(sha(temp)==FFMPEG_SHA,'FFmpeg download incomplete or altered')
        again(get,'FFmpeg download')""")
# 3 half-made environments are rebuilt
sub("""    if not pv.is_file():run([sys.executable,'-m','venv',uvvenv],env)
    if not uv.is_file():run([pv,'-m','pip','install','--require-hashes','-r',TOOLS/'uv.windows.txt'],env)""",
"""    if not healthy_venv(uvvenv):run([sys.executable,'-m','venv',uvvenv],env)
    if not uv.is_file() or run([uv,'--version'],env,check=False).returncode:again(lambda:run([pv,'-m','pip','install','--force-reinstall','--require-hashes','-r',TOOLS/'uv.windows.txt'],env),'uv install')""")
sub("""    run([uv,'python','install','--no-bin','--no-registry','3.13.5','3.12.16'],env)""","""    again(lambda:run([uv,'python','install','--no-bin','--no-registry','3.13.5','3.12.16'],env),'Python install')""")
sub("""        if not exe.is_file():run([uv,'venv','--python',ver,d],env)""","""        if not healthy_venv(d):run([uv,'venv','--python',ver,d],env)""")
sub("""        run(args+[TOOLS/(role+'.windows.txt')],env);runtime[role]=exe""","""        again(lambda:run(args+[TOOLS/(role+'.windows.txt')],env),role+' packages');runtime[role]=exe""")
# 4 an interrupted engine copy is redone instead of failing forever
sub("""    if not X.is_dir():run([sys.executable,localizer,source,shorts,'--bpy-python',X/'venv'/'Scripts'/'python.exe'],env)
    else:run([sys.executable,localizer,'--check',shorts],env)""","""    flag=ROOT/'engine_copy_unfinished'
    if flag.exists() and shorts.exists():shorts.rename(shorts.with_name('shorts.interrupted-%d'%time.time_ns()));log('Redoing an interrupted engine copy.')
    if not X.is_dir():
        flag.write_text('1')
        run([sys.executable,localizer,source,shorts,'--bpy-python',X/'venv'/'Scripts'/'python.exe'],env);flag.unlink()
    else:run([sys.executable,localizer,'--check',shorts],env)""")
# 5 half-written render records
sub("""    meta=X/'out'/f's{name}_meta.json'
    def have():""","""    meta=X/'out'/f's{name}_meta.json'
    for rec in (frames/'.provenance.json',meta):
        if rec.is_file():
            try:json.loads(rec.read_text(encoding='utf-8'))
            except ValueError:set_aside(rec)
    def have():""")
open('JUNO_V6.py','w',encoding='utf-8',newline='\n').write(s)
