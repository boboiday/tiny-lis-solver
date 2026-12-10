from bisect import*
from glob import*
f=glob('/input/*')[0]
o=open('/output/'+f[7:-3]+'.out','w')
a=map(int,open(f).read().split())
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):x=next(a);i=bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=o)