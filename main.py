import glob
f=glob.glob('/input/*.in')
d=open(f[0]).read()if f else open(0).read()
t=iter(d.split())
o=''
for _ in range(int(next(t))):
 R=int(next(t));C=int(next(t));W=C+1
 g='#'*W+'#'.join(next(t)for _ in range(R))+'#'*W
 s=g.find('S');e=g.find('E');V={s:0};q=[s]
 for p in q:
  for n in(p-1,p+1,p-W,p+W):
   if g[n]!='#'and n not in V:V[n]=V[p]+1;q+=[n]
 o+=f'{e-s and V.get(e,-1)or-1}\n'
print(o,end='')
if f:open('/output/'+f[0].split('/')[-1][:-3]+'.out','w').write(o)