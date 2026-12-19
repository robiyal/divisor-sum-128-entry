g=open;l=pow
from os import*
from math import*
def p(m):
 d=m-1;s=0
 while d%2<1:d//=2;s+=1
 for a in range(38):
  x=l(a,d,m)
  if x%(m-1)>1 and m-1 not in[x:=x**2%m for _ in range(s-1)]:return 0
 return 1
def f(m):
 r=isqrt(m)
 if r*r==m:return f(r)*2
 if p(m):return[m]
 for c in range(1,9):
  x=y=2;d=1
  while d<2:
   x=(x**2+c)%m;y=((y**2+c)**2+c)%m;d=gcd(x-y,m)
  if d<m:return f(d)+f(m//d)
i,o=getenv('MAKEFUN_INPUT_DIR','/input'),getenv('MAKEFUN_OUTPUT_DIR','/output')
a,=listdir(i);t=[]
for n in map(int,g(i+'/'+a).read().split()[1:]):
 d={}
 for q in f(n):
  d[q]=d.get(q,1)+1
 t+=str(prod((q**e-1)//~-q for q,e in d.items())),
g(o+'/'+a[:-2]+'out','w').write('\n'.join(t))