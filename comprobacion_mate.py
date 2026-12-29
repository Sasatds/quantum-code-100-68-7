import numpy as np, itertools
L=[l.strip().split('|') for l in open('certificado_n100_k68_d7.txt') if l[0] in '01']
n=100; r=len(L); X=np.array([[int(c) for c in a] for a,b in L]); Z=np.array([[int(c) for c in b] for a,b in L])
assert X.shape==Z.shape==(32,100)
print('conmutan',not ((X@Z.T+Z@X.T)%2).any())
rows=[int(''.join(map(str,list(x)+list(z))),2) for x,z in zip(X,Z)]
def rank(v):
    b={}
    for x in v:
        while x:
            h=x.bit_length()
            if h in b: x^=b[h]
            else: b[h]=x;break
    return len(b)
print('rango',rank(rows))
w=(1<<np.arange(32)).astype(np.uint64)
sX=(Z*w[:,None].astype(np.int64)).sum(0).astype(np.uint32); sZ=(X*w[:,None].astype(np.int64)).sum(0).astype(np.uint32)
P=np.stack([sX,sZ,sX^sZ],1)  # n x 3
P2=[];I2=[]
pairs=np.array(list(itertools.combinations(range(n),2)))
two=(P[pairs[:,0]][:,:,None]^P[pairs[:,1]][:,None,:]).reshape(-1)
tr=np.array(list(itertools.combinations(range(n),3)))
three=(P[tr[:,0]][:,:,None,None]^P[tr[:,1]][:,None,:,None]^P[tr[:,2]][:,None,None,:]).reshape(-1)
S=np.concatenate([np.zeros(1,np.uint32),P.reshape(-1),two,three]); u=np.sort(S)
print('sindromes',len(S),'distintos',1+int((u[1:]!=u[:-1]).sum()),'=> sin operador de peso 1..6' if (u[1:]!=u[:-1]).all() else 'COLISION')
# testigo peso 7
o=np.argsort(three); ts=three[o]; rng=np.random.default_rng(1); 
def dec3(i): return [(int(tr[i//27][j]),(i%27)//(9,3,1)[j]%3) for j in range(3)]
done=False
while not done:
    a=np.sort(rng.integers(0,n,(200000,4)),1); a=a[(np.diff(a,axis=1)>0).all(1)]; p=rng.integers(0,3,a.shape)
    s=np.bitwise_xor.reduce(P[a,p],1); k=np.searchsorted(ts,s); k[k==len(ts)]=0
    for h in np.nonzero(ts[k]==s)[0]:
        op=dec3(int(o[k[h]]))+list(zip(a[h].tolist(),p[h].tolist()))
        if len({q for q,_ in op})!=7: continue
        x=[0]*n;z=[0]*n
        for q,t in op: x[q]=int(t in(0,2)); z[q]=int(t in(1,2))
        assert not ((Z@np.array(x)+X@np.array(z))%2).any()
        v=int(''.join(map(str,x+z)),2)
        if rank(rows+[v])==r+1: print('testigo peso 7 fuera del estabilizador',sorted(op)); done=True;break
