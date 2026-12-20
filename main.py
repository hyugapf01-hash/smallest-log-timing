import re,glob
p=glob.glob('/input/*')[0]
s=sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))
open('/output'+p[6:-3]+'.out','w').write(str(s))
