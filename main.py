import glob,re
p,=glob.glob('/input/*')
open(f'/output{p[6:-2]}out','w').write(str(sum(map(int,re.findall(b'took=(\d+)ms',open(p,'rb').read())))))
