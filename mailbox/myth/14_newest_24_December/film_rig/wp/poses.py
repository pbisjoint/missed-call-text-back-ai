import json,statistics as st
def pose(c,a,b):
    R=[]
    for l in open(f'/home/claude/film/raw/{c}.jsonl'):
        j=json.loads(l)
        if 'p' in j and a<=j['f']<b: R.append(j)
    m=lambda k,i: st.median(j[k][i] for j in R)
    return [m('p',0),m('p',1),m('p',2)],[m('r',0),m('r',1)]
WIN={'09a':(266,711),'08a':(753,934),'08d':(186,268)}
