import glob,re
o,=glob.glob('/input/*');open('/output/'+o[7:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(o).read())))))