import os;p,=os.listdir('/input');a=[*open('/input/'+p)];i=1;o=''
while a[i:] :
 r,c=map(int,a[i].split());i+=r+1;g=''.join(a[i-r:i])+'#'*-~c;e=g.find('E');q=v={g.find('S')};d=0
 while q and e not in q:q={x+d for x in q for d in(1,-1,~c,-~c)if g[x+d]>'#'}-v;v|=q;d+=1
 o+=f'{q and d or-1}\n'
open(f'/output/{p[:-3]}.out','w').write(o)