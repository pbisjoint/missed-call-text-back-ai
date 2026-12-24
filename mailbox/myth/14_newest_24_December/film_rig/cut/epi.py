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
TIP=(873,637,1183,1076)
def tip(t,d): return ('inset',t,d,'06b',3968,TIP,960,385,470)
# ---------------- cold open
mark('open')
v=V('h1','h2',at=.25); S('07a',62,100,vo=v,hold=vend(v)+.2-38/30,g=.7,cap=True,txt=[tip(0,vend(v)+.2)],sfx=[('boom',0,.8)])
v=V('h3',at=.1); S('07c',340,340+int((vend(v)+.25)*30),vo=v,cap=False,sfx=[('smash',.7,.8)],shake=[(.72,18)])
v=V('h4',at=.15); S('12b',665,665+int((vend(v)+.4)*30),vo=v,cap=False,z=[(0,960,500,1.15),(2.5,960,460,1.45)],sfx=[('dun',vend(v)-.1,.55)])
mark('title')
S('12b',560,560+105,cap=False,vol=0.0,g=.5,bw=.8,z=[(0,960,540,1.0),(3.5,960,540,1.12)],txt=[('big',.0,3.5,'MYTH',250,'#b46bff',960,450),('big',.55,2.95,"THE MINECRAFT MACE THAT SHOULDN'T EXIST",58,'#ffffff',960,660),('flash',0,.35,.8)],sfx=[('big',0,.9),('bong',.55,.6)])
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
P('02c',690,800,'b4',at=2.1,z=[(0,960,540,1.0),(3.6,960,480,1.3)])
# ---------------- 3 the square
mark('square')
P('03a',0,288,'c1','c2',at=.25)
talk('03b',10,636)
P('03c',0,196,'c3','c4',at=.15,sfx=[('bruh',5.4,.4)])
talk('03c',196,938)
# ---------------- 4 the hole
mark('hole')
P('tr1',0,212,'x1','x2',at=.2)
S('04a',20,239)
P('04b',0,182,'d1',at=.4,g=1.12)
P('04c',0,82,'d2',at=.1,g=1.15)
talk('04c',82,1338,g=1.12)
mark('skel')
P('04d',0,592,'d3',at=.3,g=1.15)
P('04e',0,225,'d4','d5',at=.2,g=1.1)
# ---------------- 5 the duck
mark('duck')
P('05a',345,576,'e1',at=.6,sfx=[('wow',.0,.3)])
P('05b',0,169,'e2',at=.15)
talk('05c',230,564,g=1.05)
P('05d',0,330,'e3',at=1.2,g=1.05)
mark('wait')
talk('05e',0,700)
mark('ambush')
S('05e',985,1580,shake=[((f-985)/30,a) for f,a in((1046,20),(1217,26),(1377,22),(1551,22))],sfx=[('dun',(1032-985)/30,.5)],g=1.32)
S('05e',1580,1860,shake=[((1762-1580)/30,24)],g=1.34)
S('05e',1860,2520,shake=[((f-1860)/30,24) for f in(2181,2347)],g=1.34)
S('05e',2680,2878,shake=[((2706-2680)/30,22)],g=1.34,fade=(0,.6))
P('05f',0,110,'e4','e5',at=.2,sp=.55,g=1.25)
talk('05f',450,1011,g=1.12)
# ---------------- 6 the pit
mark('pit')
P('06a',110,296,'f1',at=.5)
talk('06a',296,682)
mark('duel')
S('06b',20,90,sfx=[('riser',0,.5)],shake=[((57-20)/30,24)])
S('06b',180,420,shake=[((303-180)/30,26)])
S('06b',420,700,vo=[('u1',1.6)],shake=[((596-420)/30,26)])
S('06b',840,1250,shake=[((f-840)/30,24) for f in(950,1139)])
S('06b',1340,1540,shake=[((1346-1340)/30,24)])
S('06b',1860,2172,vo=[('u2',1.2)],shake=[((2007-1860)/30,28)],sfx=[('crick',end_of('u2',1.2),.3)])
S('06b',2380,2660,shake=[((f-2380)/30,26) for f in(2392,2573)])
S('06b',2940,3300,shake=[((f-2940)/30,26) for f in(2999,3272)])
S('06b',3480,3855,shake=[((3501-3480)/30,30)],sfx=[('boom',(3663-3480)/30,.6)])
mark('myth')
S('06b',3855,4040,z=[(0,960,540,1.0),(1.95,960,540,1.0),(2.5,1000,790,1.6),(6.2,1000,790,1.6)],sfx=[('big',2.0,.45)])
P('06c',0,316,'f2',at=4.4)
talk('06c',316,830,z=True)
P('06c',830,1187,'f3','f4',at=2.0)
# ---------------- 7 hunted
mark('hunted')
P('07a',0,200,'g1',at=.4)
S('07a',296,365)
S('07a',365,505,shake=[((f-365)/30,26) for f in(428,478)])
S('07b',580,800,vo=[('g2',.4)])
S('07b',800,850)
S('07b',905,1115,vo=[('u3',.3)],sfx=[('dun',end_of('u3',.3),.4)])
S('07a',1596,1800,vo=[('u4',.6)],shake=[((1755-1596)/30,26)],sfx=[('bruh',end_of('u4',.6),.45)])
S('07b',1115,1130,hold=3.0,mute_at=.1,sfx=[('spite',.15,.9)])
P('07c',40,252,'u5',at=.2,sfx=[('bong',end_of('u5',.2),.35)])
S('07c',252,1130,shake=[((f-252)/30,24) for f in(361,629,767)])
S('07c',1130,1400)
S('07c',1400,1720,shake=[((1519-1400)/30,24)])
S('07c',1720,1880,shake=[((1774-1720)/30,22),((1850-1720)/30,22)])
# ---------------- 8 reading it
mark('read')
v=V('g3','g4','g5',at=.5,gap=.35); S('07a',100,150,vo=v,hold=vend(v)+.45-50/30,g=.6,txt=[tip(0,vend(v)+.45)],sfx=[('susp',0,.3)])
talk('08a',100,931)
P('08b',170,620,'i1',at=2.0,g=1.05)
mark('siblings')
P('08c',210,672,'i2',at=(668-210)/30,sfx=[('romance2',end_of('i2',(668-210)/30),.28)])
S('08d',80,426,sfx=[('heart',0,.5)])
# ---------------- the test
mark('test')
S('tm1',0,250,vo=[('t1',.2),('t2',.3+D_('t1'))],sfx=[('boom',82/30,.6),('boom',214/30,.5)],shake=[(82/30,22),(214/30,22)])
S('tm1',340,450,vo=[('t3',.05)],hold=max(0,D_('t3')+.25-110/30),sfx=[('boom',(364-340)/30,.4)],shake=[((364-340)/30,20),((425-340)/30,20)])
P('tm2',30,140,'t4',at=(101-30)/30+.25,sfx=[('smash',(101-30)/30,.8),('pipe',(101-30)/30+.05,.4)],shake=[((101-30)/30,30)])
P('tm3',30,140,'t5',at=(101-30)/30+.25,sfx=[('smash',(101-30)/30,.8),('bong',(101-30)/30+.05,.45)],shake=[((101-30)/30,30)])
P('tm4',30,326,'t6','t7',at=(102-30)/30+.5,sfx=[('smash',(102-30)/30,.8),('scratch',(102-30)/30+.35,.5)],shake=[((102-30)/30,30)])
# ---------------- 9 the square again
mark('pip')
P('09a',200,1058,'j1',at=(850-200)/30,shake=[((794-200)/30,30)])
mark('chat')
P('10a',0,150,'k1',at=.1,z=[(0,960,540,1.0),(1.2,960,540,1.0),(2.2,620,720,1.55)])
talk('10b',0,430)
P('10b',430,800,'k4',at=(722-430)/30)
mark('nobody')
S('10b',800,1220,sfx=[('dun',(866-800)/30,.4)])
# ---------------- 11 the stairs
mark('supply')
P('tc1',0,182,'s1','s2',at=.2,g=1.2,sfx=[('boom',end_of('s2',.2+D_('s1')+.24),.5)])
S('tc2',0,305,vo=[('s3',1.0)])
S('tc2',576,657)
S('tc3',0,205,vo=[('s4',.4)],sfx=[('bong',end_of('s4',.4),.4)])
S('tc4',40,340,vo=[('s5',5.0)])
P('tc5',0,235,'s6',at=4.0)
mark('rally')
talk('11a',100,897,gap=1.2)
P('11c',0,181,'l1',at=.1)
mark('battle')
P('11d',0,750,'l2',at=.15,sfx=[('riser',2.9,.5)],shake=[(f/30,22) for f in(487,550,610)])
S('11d',960,1815,shake=[((f-960)/30,22) for f in(1012,1055,1451,1514,1559)])
mark('throne')
S('11e',0,360)
S('11e',1080,1448)
mark('tower')
S('12a',0,255,sfx=[('whoosh',.4,.7)],g=1.08)
S('12a',305,379,g=1.08)
def tower(a,b,*hits,**k): return S('12b',a,b,g=1.18,shake=[((f-a)/30,24) for f in hits],**k)
tower(0,420,130,301)
tower(420,700,526)
tower(780,1040,799)
tower(1110,1530,1121,1404)
tower(1800,2160,1960,2050,2149,vo=[('u6',1.0)])
tower(2280,2460,2401)
tower(2660,2790,2682,2773)
tower(2880,3060)
tower(3260,3530,3301)
tower(3530,3800,3541,3749)
tower(4060,4150,4124)
mark('dive')
P('12b',4150,4250,'m1','m2','m3',at=.15,sp=.34,g=1.25,vol=.35,sfx=[('heart',0,.8),('riser',2.5,.5)])
S('12b',4250,4296,g=1.25,hold=2.4,z=[(0,960,540,1.0),(1.4,960,540,1.0),(2.3,515,880,1.85)],sfx=[('hit',(4253-4250)/30,.8),('boom',(4253-4250)/30+.05,.8)],shake=[((4253-4250)/30,34)])
# ---------------- 13 the last one
mark('end')
S('13a',20,423,g=1.12)
P('13a',423,532,'n1',at=.25,g=1.12)
S('13a',532,705,g=1.12)
S('13a',705,1088,g=1.12,z=[(0,960,540,1.0),(12,960,520,1.08)])
mark('card')
S('13a',1000,1088,hold=8.8,cap=False,vol=0.0,g=.38,txt=[('big',.2,11.8,'ASHENTHEFOX',130,'#b46bff',960,330),('big',.8,11.2,'subscribe if Myth is real to you',62,'#ffffff',960,500),('big',1.4,10.6,'a scripted story  ·  the other players are VexBot bots',40,'#c9d2dc',960,720),('big',1.7,10.3,'music: Kevin MacLeod (incompetech.com), CC BY 4.0',40,'#c9d2dc',960,790)],sfx=[('bell',.2,.4)])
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
