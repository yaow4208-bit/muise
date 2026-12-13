import sys,glob,os
def f(s):
 t=s.split();T=int(t[0]);i=1;o=[]
 for _ in' '*T:
  R,C=map(int,t[i:i+2]);g=t[i+2:i+2+R];i+=2+R
  S=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0];d={S:0};q=[S]
  for r,c in q:
   for x,y in((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
    if R>x>-1<y<C and(x,y)not in d and g[x][y]!='#':d[x,y]=d[r,c]+1;q+=[(x,y)]
  o+=[str(min((v for(r,c),v in d.items()if g[r][c]=='E'),default=-1))]
 return'\n'.join(o)
a=glob.glob('/input/*.in')
if a:
 os.makedirs('/output',exist_ok=1)
 for p in a:open('/output/'+p[7:-3]+'.out','w').write(f(open(p).read()))
else:print(f(sys.stdin.read()))
