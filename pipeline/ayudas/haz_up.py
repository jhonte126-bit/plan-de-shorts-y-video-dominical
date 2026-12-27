import sys
# uso: haz_up.py salida.sh ruta tam uploadId < url
# el archivo de salida lleva un enlace firmado: guardarlo fuera del repositorio
import os
b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'subida_plantilla.txt')).read()
out,f,n,u=sys.argv[1:5];url=sys.stdin.read().strip()
open(out,'w').write(b+"' "+' '.join("'%s'"%x for x in ['vidiq-upload',f,n,url,'video/mp4',u,'Transfer finished.'])+'\n')
