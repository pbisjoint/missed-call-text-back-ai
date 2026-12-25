import gzip,struct,sys,glob,os
def rd(b,i,t):
    if t==1: return struct.unpack_from('>b',b,i)[0],i+1
    if t==2: return struct.unpack_from('>h',b,i)[0],i+2
    if t==3: return struct.unpack_from('>i',b,i)[0],i+4
    if t==4: return struct.unpack_from('>q',b,i)[0],i+8
    if t==5: return struct.unpack_from('>f',b,i)[0],i+4
    if t==6: return struct.unpack_from('>d',b,i)[0],i+8
    if t in(7,11,12):
        n=struct.unpack_from('>i',b,i)[0]; w={7:1,11:4,12:8}[t]; return None,i+4+n*w
    if t==8:
        n=struct.unpack_from('>H',b,i)[0]; return b[i+2:i+2+n].decode('utf8','replace'),i+2+n
    if t==9:
        et=b[i]; n=struct.unpack_from('>i',b,i+1)[0]; i+=5; out=[]
        for _ in range(n):
            v,i=rd(b,i,et); out.append(v)
        return out,i
    if t==10:
        d={}
        while b[i]:
            et=b[i]; i+=1; k,i=rd(b,i,8); d[k],i=rd(b,i,et)
        return d,i+1
def load(p):
    b=gzip.open(p).read(); _,i=rd(b,1,8); return rd(b,i,b[0])[0]
