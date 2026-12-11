import os
import bisect
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
a=map(int,open(I+'/'+f).read().split())
w=open(O+'/'+f[:-2]+'out','w')
for _ in range(next(a)):
 n=next(a);t=[]
 for _ in range(n):x=next(a);j=bisect.bisect_left(t,x);t[j:j+1]=x,
 print(len(t), file=w)
