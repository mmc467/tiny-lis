from bisect import*
from glob import*
f,=glob('/input/*')or[0]
a=map(int,open(f).read().split())
w=open(f and'/output'+f[6:-2]+'out'or 1,'w').write
for _ in[0]*next(a):
 d=[]
 for x in[next(a)for _ in[0]*next(a)]:d[(p:=bisect_left(d,x)):p+1]=[x]
 w(f'{len(d)}\n')