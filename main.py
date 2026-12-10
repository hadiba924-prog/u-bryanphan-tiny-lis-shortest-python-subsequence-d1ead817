import os,bisect
I=os.listdir('/input')[0]
D=map(int,open('/input/'+I).read().split())
g=next
w=open(f'/output/{I[:-2]}out','w')
for _ in[0]*g(D):
 d=[]
 for _ in[0]*g(D):x=g(D);j=bisect.bisect(d,x-1);d[j:j+1]=[x]
 print(len(d),file=w)