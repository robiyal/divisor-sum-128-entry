import os
from math import gcd,isqrt
T=[v for v in range(2,100)if all(v%w for w in range(2,isqrt(v)+1))]
def pm(m):
 d=m-1;s=(d&-d).bit_length()-1;d>>=s
 for a in T[:12]:
  x=pow(a,d,m)
  if x in(1,m-1):continue
  for _ in range(s-1):
   x=x*x%m
   if x==m-1:break
  else:return 0
 return 1
def fl(m):
 c=1
 while 1:
  a=b=2;g=1
  while g==1:
   a=(a*a+c)%m;b=(b*b+c)%m;b=(b*b+c)%m
   g=gcd(a-b,m)
  if g<m:return g
  c+=1
def gr(m,b):
 r=isqrt(m)
 if r*r==m:gr(r,b);gr(r,b)
 elif m<10000 or pm(m):b[m]=b.get(m,0)+1
 else:d=fl(m);gr(d,b);gr(m//d,b)
def ds(x):
 n=x;t=1
 for p in T:
  if p*p>n:break
  if n%p<1:
   e=1
   while n%p<1:n//=p;e+=1
   t*=(p**e-1)//(p-1)
 if n>1:
  b={};gr(n,b)
  for p,e in b.items():t*=(p**(e+1)-1)//(p-1)
 return t
z=os.listdir('/input')[0]
a=open('/input/'+z).read().split()
open('/output/'+z[:-3]+'.out','w').write('\n'.join(str(ds(int(x)))for x in a[1:])+'\n')
