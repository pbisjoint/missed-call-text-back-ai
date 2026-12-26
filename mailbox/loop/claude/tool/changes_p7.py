s=open('JUNO_V6.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
sub("""def healthy_venv(d):""","""def load_json(p,default):
    if not p.is_file():return default
    try:
        v=json.loads(p.read_text(encoding='utf-8'))
        if isinstance(v,type(default)):return v
    except (ValueError,UnicodeError):pass
    p.rename(p.with_name(p.name+'.damaged-%d'%time.time_ns()));log('Set aside a damaged record: '+p.name);return default
def healthy_venv(d):""")
sub("""    p=ROOT/'APPROVED_SOURCE_PAIRS.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.is_file() else {}""","""    return load_json(ROOT/'APPROVED_SOURCE_PAIRS.json',{})""")
sub("""    bp=ROOT/'LANE_BLOCKS.json';blocks=json.loads(bp.read_text(encoding='utf-8')) if bp.is_file() else {}""","""    blocks=load_json(ROOT/'LANE_BLOCKS.json',{})""")
sub("""    st=json.loads(jf.read_text(encoding='utf-8')) if jf.is_file() else {}""","""    had=jf.is_file();st=load_json(jf,{})
    if had and not st:st={'key':None}""")
sub("""    p=W/'read_log.json';return json.loads(p.read_text(encoding='utf-8')) if p.is_file() else {}""","""    return load_json(W/'read_log.json',{})""")
open('JUNO_V7.py','w',encoding='utf-8',newline='\n').write(s)
