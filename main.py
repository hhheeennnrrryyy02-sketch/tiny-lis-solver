from bisect import*
import os,sys
a=sys.argv
p=a[1]if len(a)>1 else'/input/'+os.listdir('/input')[0]
o=a[2]if len(a)>2 else'/output/'+p.split('/')[-1][:-3]+'.out'
x=iter(map(int,open(p).read().split()))
r=[]
for _ in range(next(x)):
 d=[]
 for v in[next(x)for _ in range(next(x))]:d[bisect_left(d,v):bisect_left(d,v)+1]=v,
 r+=str(len(d)),
open(o,'w').write('\n'.join(r)+'\n')
