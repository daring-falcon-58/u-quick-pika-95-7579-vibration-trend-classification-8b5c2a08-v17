import json
from glob import glob as G
from statistics import median as M,mean as E
from math import log10 as L
def c(t,v):
 if len(v)<15:return'insufficient_data',None
 m=M(v);a=[(p,L(q)) for p,q in zip(t,v) if q>m/4];n=len(a)
 T=[p for p,_ in a];A=[q for _,q in a]
 if n<15 or T[-1]-T[0]<14:return'insufficient_data',None
 h=n//2;b=M(A[:h]);d=sorted(abs(A[i+1]-A[i]) for i in range(h-1))
 u=b+max(.08,4.708*d[len(d)//4])
 j=next((i for i in range(6,n) if A[i]>u and M(A[i:i+6])>u and T[i-1]-T[0]>=10),None)
 if j is None:return'no_change',None
 if n-j<7 or T[-1]-T[j]<14:return'insufficient_data',None
 k=j-1;o=T[j];p=j
 while k>=2 and M(A[k-2:k+3])>b+.07:k-=1
 if k<=j-1:o=.5*(T[k]+T[k+1]);p=k+1
 P=A[p:]
 f=E(P[:12]);l=E(P[-12:]);w=E(P)
 if l<b+.6*(f-b):return'spike_recovery',o
 if l-w>.1:return'sustained_rise',o
 return'step_stable',o
for f in G('/input/*.in'):
 d=json.load(open(f));r=c(*d.values())
 json.dump({'label':r[0],'onset_time':r[1]},open('/output/'+f[7:-3]+'.out','w'))
