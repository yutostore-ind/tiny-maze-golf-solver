import glob
n=glob.glob('/input/*')[0]
a=open(n).readlines()[1:];o=''
while a:
 R,C=map(int,a.pop(0).split());g=''.join(a[:R])+'#'*C;a=a[R:];v=q={g.index('S')};d=0;e=g.index('E')
 while q and e not in q:q={j+k for j in q for k in(1,-1,~C,-~C)if g[j+k]>'#'}-v;v|=q;d+=1
 o+=f'{q and d or-1}\n'
open('/output/'+n[7:-2]+'out','w').write(o)