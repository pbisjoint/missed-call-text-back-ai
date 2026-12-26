s=open('JUNO_V4.py',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# engine changed since the old frames: keep them aside and draw fresh instead of stopping forever
sub("""        run([RENDER,'-I',scene,'anim',frames,'540','960','4'],{**env,'VO_DIR':str(vo),'ZS_CACHE':str(X/'assets')},cwd=X)
        require(meta.is_file()""","""        def draw():return run([RENDER,'-I',scene,'anim',frames,'540','960','4'],{**env,'VO_DIR':str(vo),'ZS_CACHE':str(X/'assets')},check=False,cwd=X)
        r=draw()
        if r is not None and r.returncode and 'STALE FRAMES' in (r.stdout or ''):
            log('Engine changed since the old frames; keeping them aside and drawing fresh.');set_aside(frames);frames.mkdir();r=draw()
        require(r is None or r.returncode==0,'Render stopped. Run the same command again to resume; details are in the log.')
        require(meta.is_file()""")
# edit setup run a second time: copied files need no new space; a half copy is set aside
sub("""            require(shutil.disk_usage(W).free>=n+2*1024**3,'Insufficient staging space for the local edit source.')""",
"""            E=W/'edit_jobs'/name/'unstable_engine'
            if (E/'INPUT_SOURCE_MANIFEST.json').is_file():n=0
            else:
                for part in ('input','songs'):
                    if (E/part).is_dir() and any((E/part).iterdir()):set_aside(E/part)
            require(shutil.disk_usage(W).free>=n+2*1024**3,'Not enough free disk for this edit: %.1f GiB of sources plus 2 needed. Put only the needed files in Jobs/%s/Footage.'%(n/1024**3,name))""")
open('JUNO_V5.py','w',encoding='utf-8',newline='\n').write(s)
