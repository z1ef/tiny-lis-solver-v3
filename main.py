import os,bisect
m=map(int,open('/input/'+(f:=os.listdir('/input')[0])).read().split());o=open(f'/output/{f[:-2]}out','w');n=next
for _ in' '*n(m):
 d=[]
 for _ in' '*n(m):j=bisect.bisect_left(d,x:=n(m));d[j:j+1]=x,
 print(len(d),file=o)