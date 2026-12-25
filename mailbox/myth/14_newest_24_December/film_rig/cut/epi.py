# THE EPISODE, as data. Frames come from the clip logs; narration length decides the freezes
from eng import *
from narr import N
def D_(i): return ND.get(i,len(N[i].split())*.37)
C=clip
Z=[(960,520,1.0),(960,470,1.12),(930,500,1.06),(990,480,1.15)]; zi=[0]
def V(*ids,at=.2,gap=.24):
    """narration lines one after another from `at` seconds into the shot"""
    t=at; o=[]
    for i in ids: o.append((i,round(t,3))); t+=D_(i)+gap
    return o
def vend(v): return v[-1][1]+D_(v[-1][0]) if v else 0
def P(c,a,b,*ids,at=.2,hold=0,**k):
    """a shot; freezes on its last frame if the narrator needs longer"""
    v=V(*ids,at=at) if ids else []
    need=vend(v)+.22-(b-a)/FPS/k.get('sp',1.0)
    return S(c,a,b,vo=v,hold=max(hold,need,0),**k)
def talk(c,a,b,gap=.9,pre=.22,post=.42,z=True,**k):
    """a conversation without the dead air. Every jump gets another crop, so it reads as a cut"""
    q=C(c); a,b=int(a),int(b); w=[]
    for f,who,tx,i in q.say:
        e=f+int(VD(i)*FPS)
        if e<a or f>b: continue
        x,y=max(a,f-int(pre*FPS)),min(b,e+int(post*FPS))
        if w and x-w[-1][1]<gap*FPS: w[-1][1]=max(w[-1][1],y)
        else: w.append([x,y])
    if not w: return [S(c,a,b,**k)]
    out=[]
    for x,y in w:
        zi[0]+=1; zz=Z[zi[0]%4] if z and len(w)>1 else None
        out.append(S(c,x,y,z=[(0,*zz),((y-x)/30,zz[0],zz[1],zz[2]+.03)] if zz else None,**k))
    return out
AT={}
def mark(n): AT[n]=now()
def end_of(i,start): return start+D_(i)+.15   # a sound lands just after the joke, never on it
TIP=(1203,640,1508,1072)
def tip(t,d): return ('inset',t,d,'06b',6377,TIP,960,385,470)
# ---------------- cold open
mark('open')
v=V('h1','h2',at=.25); S('07a',62,100,vo=v,hold=vend(v)+.2-38/30,g=.7,cap=True,txt=[tip(0,vend(v)+.2)],sfx=[('boom',0,.8)])
v=V('h3',at=.1); S('07c',2082,2082+int((vend(v)+.25)*30),vo=v,cap=False,sfx=[('smash',.7,.8)],shake=[(.72,18)])
v=V('h4',at=.15); S('12b',505,505+int((vend(v)+.4)*30),vo=v,cap=False,z=[(0,960,450,1.15),(2.5,960,400,1.45)],sfx=[('dun',vend(v)-.1,.55)])
mark('title')
S('12b',1392,1392+105,cap=False,vol=0.0,g=.5,bw=.8,z=[(0,960,540,1.0),(3.5,960,540,1.12)],txt=[('big',.0,3.5,'MYTH',250,'#b46bff',960,450),('big',.55,2.95,"THE MINECRAFT MACE THAT SHOULDN'T EXIST",58,'#ffffff',960,660),('flash',0,.35,.8)],sfx=[('big',0,.9),('bong',.55,.6)])
# ---------------- 1 the night
mark('town')
P('01a',32,256,'a1',at=.3,sfx=[('whoosh',0,.5)])
P('01b',32,151,'a2','a3',at=.55,z=[(0,960,540,1.0),(9,960,500,1.18)])
mark('garrick')
talk('01c',92,662)
P('01c',662,940,'a4',at=(944-662)/30-.2-D_('a4'),sfx=[('pipe',(819-662)/30,.55)],shake=[((819-662)/30,24)])
talk('01c',940,1996)
# ---------------- 2 the vault
mark('vault')
P('02a',32,447,'b1','b2',at=2.9)
S('02b',20,420)
P('02c',0,92,'b3',at=.15)
mark('king')
S('02c',92,200); S('02c',262,690,sfx=[('scratch',(294-262)/30-.35,.55)])
P('02c',690,797,'b4',at=2.1,z=[(0,960,540,1.0),(3.6,960,480,1.3)])
# ---------------- 3 the square
mark('square')
P('03a',0,288,'c1','c2',at=.25)
talk('03b',10,636)
P('03c',0,196,'c3','c4',at=.15,sfx=[('bruh',5.4,.4)])
talk('03c',196,938)
# ---------------- 4 the hole
mark('hole')
P('tr1',0,212,'x1','x2',at=.2)
S('04a',20,235)
P('04b',0,182,'d1',at=.4,g=1.12)
P('04c',0,82,'d2',at=.1,g=1.15)
talk('04c',82,1338,g=1.12)
mark('skel')
P('04d',0,215,'d3',at=.3,g=1.15)
S('04d',425,600,g=1.15)
P('04e',0,224,'d4','d5',at=.2,g=1.1)
# ---------------- 5 the duck
mark('duck')
P('05a',285,540,'e1',at=.6,sfx=[('wow',.0,.3)])
P('05b',0,169,'e2',at=.15)
talk('05c',230,564,g=1.05)
P('05d',0,330,'e3',at=1.2,g=1.05)
mark('wait')
talk('05e',0,700)
mark('ambush')
S('05e',985,1585,shake=[((f-985)/30,24) for f in (1040, 1184, 1297)],sfx=[('dun',(1032-985)/30,.5)],g=1.32)
S('05e',1585,1860,shake=[((f-1585)/30,24) for f in (1695, 1765)],g=1.34)
S('05e',1860,2520,shake=[((f-1860)/30,24) for f in (1945, 2205)],g=1.34)
S('05e',2680,2878,g=1.34,fade=(0,.6))
P('05f',0,110,'e4','e5',at=.2,sp=.55,g=1.25)
talk('05f',450,1011,g=1.12)
# ---------------- 6 the pit
mark('pit')
P('06a',110,296,'f1',at=.5)
talk('06a',296,684)
mark('duel')
S('06b',0,110,sfx=[('riser',0,.5)])
S('06b',420,720,vo=[('u1',1.6)],shake=[((f-420)/30,26) for f in (511, 579, 653)])
S('06b',840,1200,shake=[((f-840)/30,24) for f in (958, 1051, 1143)])
S('06b',1500,1760,shake=[((f-1500)/30,24) for f in (1533, 1672, 1737)])
S('06b',1830,2110,vo=[('u2',1.2)],shake=[((f-1830)/30,28) for f in (1860, 1926)],sfx=[('crick',end_of('u2',1.2),.3)])
S('06b',2320,2540,shake=[((f-2320)/30,26) for f in (2331, 2466, 2520)])
S('06b',2625,2810,shake=[((f-2625)/30,30) for f in (2656, 2726)])
S('06b',4430,4700,shake=[((f-4430)/30,30) for f in (4650,)])
S('06b',5740,5900,shake=[((f-5740)/30,30) for f in (5795,)])
S('06b',5940,6125,shake=[((f-5940)/30,30) for f in (6088,)],sfx=[('boom',(6088-5940)/30,.6)])
S('06b',6125,6264)
mark('myth')
S('06b',6264,6463,z=[(0,960,540,1.0),(1.9,960,540,1.0),(2.5,1350,850,1.7),(7.0,1350,850,1.7)],sfx=[('big',2.0,.45)])
P('06c',0,300,'f2',at=4.4)
talk('06c',300,870,z=True)
P('06c',870,1185,'f3','f4',at=1.6)
# ---------------- 7 hunted
mark('hunted')
P('07a',0,200,'g1',at=.4)
S('07a',318,420)
S('07a',420,720,shake=[((f-420)/30,24) for f in (520, 640, 665)])
P('07a',740,920,'g2',at=.3,shake=[((f-740)/30,24) for f in (800, 860)])
S('07a',920,1190,shake=[((f-920)/30,24) for f in (1140,)])
P('07a',1940,2110,'u3',at=.2,sfx=[('dun',end_of('u3',.2),.4)])
S('07a',2180,2360)
S('07b',0,190)
S('07b',2440,2640)
S('07c',552,650,hold=1.0)
S('07c',2082,2420,shake=[((f-2082)/30,22) for f in (2086, 2330)])
P('07c',2440,2640,'u5',at=.2,sfx=[('bong',end_of('u5',.2),.35)])
S('07c',2640,2920,shake=[((f-2640)/30,22) for f in (2660, 2800)])
S('07c',3020,3340,shake=[((f-3020)/30,24) for f in (3050, 3280)])
S('07c',3460,3700)
# ---------------- 8 reading it
mark('read')
v=V('g3','g4','g5',at=.5,gap=.35); S('07a',100,150,vo=v,hold=vend(v)+.45-50/30,g=.6,txt=[tip(0,vend(v)+.45)],sfx=[('susp',0,.3)])
talk('08a',104,936)
P('08b',170,620,'i1',at=2.0,g=1.05)
mark('siblings')
P('08c',207,672,'i2',at=(665-207)/30,sfx=[('romance2',end_of('i2',(665-207)/30),.28)])
S('08d',80,426,sfx=[('heart',0,.5)])
# ---------------- the test
mark('test')
S('tm1',0,250,vo=[('t1',.2),('t2',.3+D_('t1'))],sfx=[('boom',73/30,.6),('boom',136/30,.5)],shake=[(73/30,22),(136/30,22)])
S('tm1',250,372,vo=[('t3',.05)],hold=max(0,D_('t3')+.25-122/30),sfx=[('boom',(277-250)/30,.4)],shake=[((277-250)/30,20)])
P('tm2',30,139,'t4',at=(103-30)/30+.25,sfx=[('smash',(103-30)/30,.8),('pipe',(103-30)/30+.05,.4)],shake=[((103-30)/30,30)])
P('tm3',30,139,'t5',at=(103-30)/30+.25,sfx=[('smash',(103-30)/30,.8),('bong',(103-30)/30+.05,.45)],shake=[((103-30)/30,30)])
P('tm4',30,325,'t6','t7',at=(101-30)/30+.5,sfx=[('smash',(101-30)/30,.8),('scratch',(101-30)/30+.35,.5)],shake=[((101-30)/30,30)])
# ---------------- 9 the square again
mark('pip')
S('09a',190,711,hold=.25)
S('09p',30,205,g=1.08,z=[(0,960,540,1.0),(1.8,960,620,1.4),(3.0,960,620,1.4),(5.8,960,540,1.15)],sfx=[('heart',0,.8),('boom',(86-30)/30,.8)],shake=[((86-30)/30,26)])
P('09b',0,266,'j1',at=3.2,g=1.08,sfx=[])
mark('chat')
S('10a',40,132)
P('10a',136,138,'k1',at=.15,z=[(0,960,540,1.0),(.9,620,720,1.5)])
S('10a',138,401,z=(620,720,1.5))
talk('10b',0,296)
P('10b',302,430,'k4',at=.1)
mark('nobody')
S('10b',430,800,sfx=[('dun',(458-430)/30,.4)])
# ---------------- 11 the stairs
mark('supply')
P('tc1',0,190,'s1','s2',at=.2,g=1.2,sfx=[('boom',end_of('s2',.2+D_('s1')+.24),.5)])
S('tc2',0,380,vo=[('s3',1.0)])
S('tc2',835,1050)
S('tc3',0,345,vo=[('s4',.4)],sfx=[('bong',end_of('s4',.4),.4)])
S('tc4',40,340,vo=[('s5',5.0)])
S('tc4',640,900)
P('tc5',0,223,'s6',at=4.0)
mark('rally')
talk('11a',100,897,gap=1.2)
P('11c',0,181,'l1',at=.1)
mark('battle')
P('11d',0,750,'l2',at=.15,sfx=[('riser',2.9,.5)],shake=[(f/30,22) for f in(487,550,610)])
S('11d',960,1300,shake=[((1246-960)/30,24)])
mark('throne')
S('11e',20,486)
mark('tower')
S('12a',0,251,sfx=[('whoosh',.4,.7)],g=1.08)
def tower(a,b,*hits,**k): k.setdefault('g',1.18); return S('12b',a,b,shake=[((f-a)/30,24) for f in hits],**k)
def pearl(a,throw,land,b,**k):
    """a fall and the pearl that fixes it: real speed for the throw and the landing, fast through the flight"""
    tower(a,throw+14,**k); tower(throw+14,land-10,sp=2.6,**k); tower(land-10,b,land,sfx=[('whoosh',0,.3)],**k)
tower(196,545,526)
tower(545,690)
pearl(690,708,795,812)
pearl(862,871,957,976)
pearl(1085,1107,1187,1202)
tower(1245,1500,1300,1404)
tower(1532,1655,vo=[('u6',.3)],hold=2.0)
tower(1985,2184,2040,2127)
tower(2250,2395,2300)
tower(2446,2492,2457)
tower(2672,2755,2731)
tower(2784,3035,2910,3027)
tower(3492,3655,3603,sfx=[('whoosh',(3579-3492)/30,.3)])
tower(3655,3815,3659,3704)
tower(3985,4292,4190,4235)
P('12b',4300,4420,'m1','m2','m3',at=.15,sp=.5,g=1.2,sfx=[('riser',2.0,.4)],shake=[((4351-4300)/30/.5,26)])
tower(4436,4602)
tower(4762,5025,4905)
mark('dive')
tower(6607,6644,sfx=[('heart',0,.8)])
S('12b',6644,6672,g=1.25,sp=.3,sfx=[('hit',(6657-6644)/30/.3,.8),('boom',(6657-6644)/30/.3+.05,.8)],shake=[((6657-6644)/30/.3,34)])
S('12b',6672,6740,g=1.25,z=[(0,960,540,1.0),(.8,960,540,1.8),(2.2,960,540,1.8)])
S('12b',6740,6768,g=1.25,hold=2.0,z=[(0,960,540,1.0),(.5,500,800,1.9)],sfx=[('boom',.2,.6)])
# ---------------- 13 the last one
mark('end')
S('13a',0,345,g=1.12)
P('13a',345,448,'n1',at=.25,g=1.12)
S('13a',448,620,g=1.12)
S('13a',620,1010,g=1.12,z=[(0,960,540,1.0),(13,960,520,1.08)])
mark('card')
S('13a',922,1010,hold=8.8,cap=False,vol=0.0,g=.38,txt=[('big',.2,11.8,'ASHENTHEFOX',130,'#b46bff',960,330),('big',.8,11.2,'subscribe if Myth is real to you',62,'#ffffff',960,500),('big',1.4,10.6,'a scripted story  ·  the other players are VexBot bots',40,'#c9d2dc',960,720),('big',1.7,10.3,'music: Kevin MacLeod (incompetech.com), CC BY 4.0',40,'#c9d2dc',960,790)],sfx=[('bell',.2,.4)])
mark('fin')
# ---------------- music: each cue runs to the next one
CUES=[('open','Impact Prelude',.34,0),('town','Minstrel Guild',.34,0),('garrick','Dark Walk',.3,0),('vault','Sneaky Snitch',.3,0),('king','Hidden Agenda',.32,0),('square','Master of the Feast',.28,0),('hole','Investigations',.34,0),('skel','Volatile Reaction',.34,0),('duck','Fluffing a Duck',.3,0),('wait','Darkest Child',.26,0),('ambush','Volatile Reaction',.4,40),('pit','Crossing the Chasm',.3,0),('duel','Five Armies',.4,0),('myth','Echoes of Time',.34,0),('hunted','Strength of the Titans',.4,0),('read','Echoes of Time',.36,60),('siblings','Lost Time',.3,0),('test','Fluffing a Duck',.34,0),('pip','Heartbreaking',.4,0),('chat','Lost Time',.34,50),('nobody','Unholy Knight',.36,0),('supply','Hitman',.34,0),('rally','All This',.3,0),('battle','Five Armies',.42,30),('throne','Movement Proposition',.3,0),('tower','Despair and Triumph',.4,60),('dive','Echoes of Time',.2,100),('end','All This',.3,100),('fin',None,0,0)]
for (n,tr,g,off),(m,*_) in zip(CUES,CUES[1:]):
    a,b=max(0,AT[n]-.3),AT[m]+.5
    if m=='myth': b=AT[m]-.5
    if n=='myth': a=AT[n]+.6
    if tr: M(tr,a,b,g,off,.6,.35 if m=='myth' else 1.4)
def check():
    """narration talking over a character, or running past its shot"""
    bad=0
    for s in SEG:
        nar=[(o,o+D_(i),i) for i,o,*_ in s['vo']]
        for a,b,i in nar:
            if b>s['dur']+.05: print('   past end',s['c'],i,round(b-s['dur'],2)); bad+=1
            if a<-0.01: print('   negative',i); bad+=1
            for f,who,tx,j in C(s['c']).say:
                if f>=s['b']: continue
                x=(f-s['a'])/30/s['sp']; y=x+VD(j)
                if min(b,y)-max(a,x)>.25 and y>0 and x<s['dur']: print(f'   overlap {i} with {who}: {tx[:30]} by {min(b,y)-max(a,x):.1f}s'); bad+=1
    used={i for s in SEG for i,*_ in s['vo']}
    print('unused lines',[i for i in N if i not in used])
    print(f'{len(SEG)} shots, {T[0]/60:.2f} min, problems {bad}')
    for n,t in AT.items(): print(f'{n} {int(t//60)}:{int(t%60):02d}',end=' | ')
    print()
if __name__=='__main__': check()
