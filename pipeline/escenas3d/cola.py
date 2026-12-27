# Cola de grabación de escenas 3D: python3 cola.py <carpeta_de_trabajo> <carpeta_salida> <mods> [n]
# Lee <carpeta_de_trabajo>/cola.txt (se le pueden ir sumando líneas): html|escena|segundos|clave|cam|desde_seg   (cam y desde son opcionales)
# Graba hasta n escenas a la vez y termina cuando encuentra la línea FIN y no queda nada.
import sys,os,subprocess,time,glob,math
W,OUT,MODS=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 3
act={};vis=set();t0=time.time()
def listo(k,seg,des):
    n=len(glob.glob(f'{OUT}/{k}/*.jpg'));return n>=math.ceil(seg*30)-int(des*30)
while True:
    fin=False;pend=[]
    for l in open(f'{W}/cola.txt'):
        l=l.strip()
        if l=='FIN':fin=True;continue
        if not l or l[0]=='#' or l in vis:continue
        pend.append(l)
    for l,p in list(act.items()):
        if p.poll() is not None:
            print(f'{time.time()-t0:6.0f}s',('listo' if p.returncode==0 else 'FALLO'),l,flush=True);del act[l]
    while pend and len(act)<N:
        l=pend.pop(0);vis.add(l);a=(l.split('|')+['','',''])[:6];des=float(a[5] or 0);seg=float(a[2])
        if listo(a[3],seg,des):print('ya estaba',a[3],flush=True);continue
        act[l]=subprocess.Popen(['node',f'{W}/foto.js',a[0],f'{OUT}/{a[3]}','--mods',MODS,'--escena',a[1],'--secuencia',str(seg),'--tam','1920x1080','--desde',str(int(des*30)),'--cam',a[4]],cwd=W,stdout=open(f'{W}/{a[3]}.log','w'),stderr=subprocess.STDOUT)
    if fin and not act and not pend:break
    time.sleep(1)
print('cola terminada',flush=True)
