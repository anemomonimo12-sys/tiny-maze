from os import*;del open
I,O=[getenv(f'MAKEFUN_{s}PUT_DIR',f'/{s}put'.lower())for s in('IN','OUT')];n,=listdir(I);o=open(O+'/'+n[:-2]+'out','w');L=open(I+'/'+n).read().split()[1:]
while L:
 R,C=map(int,L[:2]);m='#'*C+'#'.join(L[2:2+R]);L=L[2+R:];e=m.index('E');f={m.index('S')};v={*f};d=0
 while f and e not in f:f={j for i in f for j in(i-1,i+1,i+~C,i-~C)if j not in v and m[j:j+1]>'#'};v|=f;d+=1
 o.write(f'{d*(e in f)or-1}\n')
