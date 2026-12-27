import subprocess,sys,numpy as np,os
d,f=sys.argv[1],sys.argv[2];os.chdir(d)
def au(args):
    r=subprocess.run(['ffmpeg','-v','error',*args,'-ac','1','-ar','44100','-f','f32le','-'],capture_output=True);return np.frombuffer(r.stdout,'<f4')
def lufs(args):
    r=subprocess.run(['ffmpeg','-hide_banner',*args,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1]
    return [l.strip() for l in r.splitlines() if l.strip().startswith(('I:','Peak:'))]
v=au(['-i','voz.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100']);x=au(['-i','sfx.wav'])*.22
m=au(['-i','musica.wav','-i','voz.wav','-filter_complex','[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,apad[k];[0:a]volume=%s[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=320'%os.environ.get('VOL_MUSICA','0.85')])
n=min(map(len,(v,x,m)));v,x,m=v[:n],x[:n],m[:n];db=lambda a:20*np.log10(np.sqrt(np.mean(a**2))+1e-9);w=4410
E=np.array([np.sqrt(np.mean(v[i:i+w]**2)) for i in range(0,n-w,w)]);h=np.repeat(E>.03,w);k=len(h)
print('con voz: voz %.1f, música %.1f, efectos %.1f dB'%(db(v[:k][h]),db(m[:k][h]),db(x[:k][h])));print('sin voz: música %.1f dB'%db(m[:k][~h]))
print('mezcla final',lufs(['-i',f]))
r=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration,nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.split();print(r)
def cu(t):
    q=subprocess.run(['ffmpeg','-v','error',*t,'-i','video_only.mp4','-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;return np.frombuffer(q,'u1').astype(float)
a,b,c=cu([]),cu(['-sseof','-0.04']),cu(['-ss','5']);print('diferencia último/primer cuadro %.1f (contra otro cuadro cualquiera %.1f) de 255'%(np.abs(a-b).mean(),np.abs(a-c).mean()))
