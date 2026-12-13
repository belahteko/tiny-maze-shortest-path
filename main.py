from glob import*
p,=glob('/input/*');t=open(p).read().split()[1:];o=open(f'/output/{p[7:-2]}out','w')
while t:
 R,W=map(int,t[:2]);h='#'*-~W;g=h+'#'.join(t[2:2+R])+h;t=t[2+R:];x=g.index;f=v={x('S')};d=0
 while f and{x('E')}-f:f={i+s for i in f for s in(1,-1,~W,-~W)if g[i+s]>'#'}-v;v|=f;d+=1
 print(f and d or-1,file=o)
