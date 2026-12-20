import sys,json,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; GOLD=(240,200,100)
vid,cfg,out,moff=sys.argv[1:5]; c=json.load(open(cfg))
f=ImageFont.truetype(FB,72); fs=ImageFont.truetype(FB,60)
def wrap(t,font,mw):
    L=[];s=''
    for x in t.split():
        z=(s+' '+x).strip()
        if font.getlength(z)<=mw: s=z
        else: L.append(s); s=x
    L.append(s); return L
def card(text,gold,path,font,num=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    lines=wrap(text,font,W-220); lh=font.size+18; bh=len(lines)*lh+70+(90 if num else 0); bw=W-120
    x0=60;y0=int(H*0.42-bh/2)
    d.rounded_rectangle([x0,y0,x0+bw,y0+bh],radius=36,fill=(10,10,10,200))
    y=y0+35
    if num:
        nf=ImageFont.truetype(FB,64); t=str(num); d.text((W/2-nf.getlength(t)/2,y),t,font=nf,fill=GOLD); y+=90
    gw=[g.lower() for g in gold]
    for l in lines:
        x=W/2-font.getlength(l)/2
        for wd in l.split():
            col=GOLD if wd.strip('.,!?:').lower() in gw else (255,255,255)
            d.text((x,y),wd,font=font,fill=col); x+=font.getlength(wd+' ')
        y+=lh
    im.save(path)
segs=[];t=0.0
card(c['hook'],c['gold'],out+'.h.png',f); segs.append((out+'.h.png',0,2.8)); t=2.8
for i,it in enumerate(c['items']):
    p=out+f'.i{i}.png'; card(it,c.get('igold',[]),p,fs,num=i+1); segs.append((p,t,t+1.9)); t+=1.9
card('Salva e segue pra mais',['segue'],out+'.end.png',f); D=t+2.6; segs.append((out+'.end.png',t,D))
inp=['-ss','1','-stream_loop','-1','-i',vid]
fc=f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,eq=brightness=-0.06:saturation=1.1,setsar=1[v0];'
prev='v0'
for k,(p,a,b) in enumerate(segs):
    inp+=['-loop','1','-i',p]; fc+=f"[{prev}][{k+1}:v]overlay=0:0:enable='between(t,{a},{b-0.001})'[v{k+1}];"; prev=f'v{k+1}'
n=len(segs)+1; inp+=['-ss',moff,'-i',__import__('os').environ.get('MUSIC','/home/claude/musica/musica-padrao.mp3')]
fc+=f'[{prev}]trim=0:{D}[v];[{n}:a]atrim=0:{D},asetpts=PTS-STARTPTS,volume=0.85,afade=t=out:st={D-0.8}:d=0.8[a]'
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(D),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac',out],check=True)
print(out,D)
