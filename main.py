import os
f,=os.listdir(i:='/input/');o=open('/output/'+f[:-2]+'out','w');n=next;L=iter(open(i+f).read().split())
for _ in[0]*int(n(L)):
 R,C=int(n(L)),int(n(L));g='#'.join(n(L)for _ in[0]*R)+'#'*-~C;k=g.find;q=v={k('S')};e=k('E');d=0
 while q and e not in q:d+=1;q={j for i in q for j in(i-1,i+1,i+~C,i-~C)if g[j]!='#'}-v;v|=q
 print(d*(e in q)or-1,file=o)