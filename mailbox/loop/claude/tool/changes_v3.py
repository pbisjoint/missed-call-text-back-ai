s=open('JUNO_V2.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# log works before the work folder exists (--doctor on a new folder)
sub("""    print(s,flush=True)
    with LOG.open""","""    print(s,flush=True)
    LOG.parent.mkdir(parents=True,exist_ok=True)
    with LOG.open""")
# binding needs _checks even when the voice step failed; its failure blocks Shorts only
sub("""    run([sys.executable,TOOLS/'native_bindings.py',ROOT],env)
""","""    (ROOT/'_checks').mkdir(exist_ok=True)
    try:run([sys.executable,TOOLS/'native_bindings.py',ROOT],env)
    except Exception as e:blocks['bindings']=str(e);log('SHORTS BINDING BLOCKED: '+str(e))
""")
# finish turns PNG frames into JPG: a late crash must not redraw them
sub("""    check_storage(lane);scene=X/'scripts'/f'short_{name}.py';verify_pair(name)
    run([RENDER,'-I',scene,'anim',frames,'540','960','4'],{**env,'VO_DIR':str(vo),'ZS_CACHE':str(X/'assets')},cwd=X)
    meta=X/'out'/f's{name}_meta.json';require(meta.is_file(),'No scene metadata.')
    m=json.loads(meta.read_text(encoding='utf-8'));expected=max(int(v[1]) for v in m['shots'].values())
    ids=sorted(int(p.stem[2:]) for p in frames.glob('f_*.png') if re.fullmatch(r'f_[0-9]+',p.stem) and png_ok(p))
    require(ids==list(range(expected)) or ids==list(range(1,expected+1)),'Frames missing: %d of %d. Run the same command again to resume.'%(len(ids),expected))
""","""    check_storage(lane);scene=X/'scripts'/f'short_{name}.py';verify_pair(name)
    meta=X/'out'/f's{name}_meta.json'
    def have():
        def num(p):return int(p.stem[2:]) if re.fullmatch(r'f_[0-9]+',p.stem) else None
        done={num(p) for p in frames.glob('f_*.png') if png_ok(p)}|{num(p) for p in frames.glob('f_*.jpg') if jpg_ok(p)}
        return sorted(done-{None})
    def complete():
        if not meta.is_file():return False
        n=max(int(v[1]) for v in json.loads(meta.read_text(encoding='utf-8'))['shots'].values());ids=have()
        return ids==list(range(n)) or ids==list(range(1,n+1))
    if complete():log('Resume: all frames already drawn.')
    else:
        run([RENDER,'-I',scene,'anim',frames,'540','960','4'],{**env,'VO_DIR':str(vo),'ZS_CACHE':str(X/'assets')},cwd=X)
        require(meta.is_file(),'No scene metadata.')
        require(complete(),'Frames missing (%d present). Run the same command again to resume.'%len(have()))
""")
sub("""def set_aside(p):
    if""","""def jpg_ok(p):
    with p.open('rb') as f:
        if f.read(2)!=b'\\xff\\xd8':return False
        f.seek(-2,2);return f.read(2)==b'\\xff\\xd9'
def set_aside(p):
    if""")
# doctor also from the dashboard box
sub("if a in (['check'],['jobs'],['bootstrap'],['devices']):","if a in (['check'],['jobs'],['bootstrap'],['devices'],['doctor']):")
sub("""    require(state.get('ready'),'Bootstrap must pass before engine jobs.')""","""    if a==('doctor',):
        bad=doctor();require(not bad,'; '.join(bad));return
    require(state.get('ready'),'Bootstrap must pass before engine jobs.')""")
open('JUNO_V3.py','w',encoding='utf-8',newline='\n').write(s)
