import glob,re
f=glob.glob('/input/*')[0]
open('/output'+f[6:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))
