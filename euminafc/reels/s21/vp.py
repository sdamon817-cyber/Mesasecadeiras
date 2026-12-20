import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';GOLD=(240,200,100)
vid,frase,out,moff=sys.argv[1:5]
im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
for y in range(H):
  a=int(110*abs(y-H*0.45)/(H*0.55)); d.line([(0,y),(W,y)],fill=(0,0,0,max(0,150-a)))
f=ImageFont.truetype(FB,76);ws=frase.split();L=[];c=[]
for w in ws:
  t=' '.join(x.strip('*') for x in c+[w])
  if c and f.getlength(t)>900:L.append(c);c=[w]
  else:c.append(w)
L.append(c);y=H*0.45-len(L)*96/2
for ln in L:
  x=W/2-f.getlength(' '.join(p.strip('*') for p in ln))/2
  for i,p in enumerate(ln):
    t=p.strip('*')+(' ' if i<len(ln)-1 else '')
    d.text((x+3,y+4),t,font=f,fill=(0,0,0,150));d.text((x,y),t,font=f,fill=GOLD if p.startswith('*') else (255,255,255))
    x+=f.getlength(t)
  y+=96
im.save(out+'.ov.png')
D=8
fc=(f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,eq=brightness=-0.05:saturation=1.08,setsar=1[b];'
    f'[1:v]format=rgba,fade=in:st=0.3:d=0.5:alpha=1[t];[b][t]overlay=0:0,trim=0:{D}[v];'
    f'[2:a]atrim=0:{D},asetpts=PTS-STARTPTS,volume=0.85,afade=t=in:d=0.3,afade=t=out:st={D-0.8}:d=0.8[a]')
subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',vid,'-loop','1','-i',out+'.ov.png','-ss',moff,'-i',os.environ['MUSIC'],
  '-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(D),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac',out],check=True)
print(out)
