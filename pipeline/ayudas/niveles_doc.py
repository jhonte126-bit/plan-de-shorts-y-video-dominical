import subprocess,sys,json,numpy as np,os
os.chdir(sys.argv[1]);VM=os.environ.get('VOL_MUSICA','0.85')
def au(a):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'<f4')
v=au(['-i','voz.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100']);x=au(['-i','sfx.wav'])*.22
m=au(['-i','musica.wav','-i','voz.wav','-filter_complex','[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,apad[k];[0:a]volume=%s[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=320'%VM])
n=max(map(len,(v,x,m)));v,x,m=[np.pad(a,(0,n-len(a))) for a in(v,x,m)];db=lambda a:20*np.log10(np.sqrt(np.mean(a**2))+1e-9);w=2205
C=[c['t'] for c in json.load(open('video.json'))['capitulos']]+[762,782];h=np.repeat(np.sqrt(np.mean(v[:n//w*w].reshape(-1,w)**2,1))>.03,w)
for i in range(len(C)-1):
    a,b=int(C[i]*22050),min(int(C[i+1]*22050),len(h));q=h[a:b]
    f=lambda s:db(s[a:b][q]) if q.any() else -99
    print('cap %2d  con voz: voz %.1f  música %.1f  efectos %.1f | pausas: música %.1f  | pico efectos %.1f'%(i,f(v),f(m),f(x),db(m[a:b][~q]) if (~q).any() else -99,20*np.log10(abs(x[a:b]).max()+1e-9)))
