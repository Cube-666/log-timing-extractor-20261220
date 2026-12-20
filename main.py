o=open;from os import*;from re import*
chdir(getenv('MAKEFUN_INPUT_DIR','/input'));f,=listdir();s=sum(map(int,findall(r'took=(\d{1,30})ms',o(f).read())));chdir(getenv('MAKEFUN_OUTPUT_DIR','/output'));print(s,file=o(f[:-2]+'out','w'))
