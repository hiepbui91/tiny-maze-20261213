import os
f=os.listdir('/input')[0];t=open('/input/'+f).read().split();o=[];i=1
for _ in' '*int(t[0]):
 R,C=int(t[i]),int(t[i+1]);i+=2;W=C+2
 g=list('#'*W+'##'.join(t[i:i+R])+'#'*W);i+=R
 s=g.index('S');e=g.index('E');q=[s];g[s]='#';d=a=-1
 while q:
  d+=1
  if e in q:a=d;break
  n=[]
  for p in q:
   for x in p-W,p+W,p-1,p+1:
    if g[x]!='#':g[x]='#';n+=x,
  q=n
 o+=str(a),
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
