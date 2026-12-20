import glob as g
f=g.glob('/input/*')[0]
open('/output/'+f[7:-2]+'out','w').write(str(sum(map(int,g.re.findall('took=(\d+)ms',open(f).read())))))