import os
from math import gcd,isqrt
P=[p for p in range(2,1000)if all(p%q for q in range(2,isqrt(p)+1))]
def prime(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P[:12]:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=r=q=g=1;ys=x=y
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(64,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=64
   r*=2
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def fac(n,c):
 if n<2:return
 r=isqrt(n)
 if r*r==n:fac(r,c);fac(r,c)
 elif n<10**6 or prime(n):c[n]=c.get(n,0)+1
 else:d=rho(n);fac(d,c);fac(n//d,c)
def sigma(x):
 n=x;t=1
 for p in P:
  if p*p>n:break
  if n%p<1:
   e=1
   while n%p<1:n//=p;e+=1
   t*=(p**e-1)//(p-1)
 if n>1:
  c={};fac(n,c)
  for p,e in c.items():t*=(p**(e+1)-1)//(p-1)
 return t
name=os.listdir("/input")[0]
nums=list(map(int,open("/input/"+name,"rb").read().split()))
out="\n".join(str(sigma(x))for x in nums[1:1+nums[0]])+"\n"
open("/output/"+name[:-3]+".out","w").write(out)
