import math
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageChops
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
F=lambda s: ImageFont.truetype(A,s)
GOLD=(255,214,10); RED=(235,40,40); WHITE=(255,255,255)
OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-misterios-nao-resolvidos/thumbnails"
import os; os.makedirs(OUT,exist_ok=True)

def vivid(im, sat=1.55, con=1.25, bri=1.12):
    im=ImageEnhance.Color(im).enhance(sat); im=ImageEnhance.Contrast(im).enhance(con); return ImageEnhance.Brightness(im).enhance(bri)
def fit(im,W,H,cx=.5,cy=.5,zoom=1.0):
    s=max(W/im.width,H/im.height)*zoom; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    x=int((im.width-W)*cx); y=int((im.height-H)*cy); return im.crop((x,y,x+W,y+H))
def vignette(im,k=0.55):
    W,H=im.size; m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m); d.ellipse([-W*.25,-H*.35,W*1.25,H*1.35],fill=255)
    m=m.filter(ImageFilter.GaussianBlur(W*.12)); dark=Image.new("RGB",(W,H),(0,0,0))
    return Image.composite(im,Image.blend(im,dark,k+.2),m)
def text(im,xy,s,font,fill=WHITE,stroke=10,glow=None,anchor="la"):
    W,H=im.size
    if glow:
        g=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(g).text(xy,s,font=font,fill=glow+(255,),anchor=anchor,stroke_width=stroke+8,stroke_fill=glow+(255,))
        g=g.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(g)
    d=ImageDraw.Draw(im); d.text((xy[0]+6,xy[1]+7),s,font=font,fill=(0,0,0,255),anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0,255))
    d.text(xy,s,font=font,fill=fill+(255,),anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0,255))
def qmark(im,cx,cy,r):
    d=ImageDraw.Draw(im); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=RED+(255,),outline=WHITE+(255,),width=int(r*.12))
    d.text((cx,cy+r*.04),"?",font=F(int(r*1.7)),fill=WHITE+(255,),anchor="mm")
def circle(im,cx,cy,rx,ry,col=RED,w=12):
    d=ImageDraw.Draw(im); d.ellipse([cx-rx-5,cy-ry-5,cx+rx+5,cy+ry+5],outline=(0,0,0,255),width=w+8); d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],outline=col+(255,),width=w)
def arrow(im,p0,p1,col=RED,w=22):
    d=ImageDraw.Draw(im); a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); L=70
    q=(p1[0]-math.cos(a)*L*.6,p1[1]-math.sin(a)*L*.6)
    for c,ww in(((0,0,0,255),w+12),(col+(255,),w)): d.line([p0,q],fill=c,width=ww)
    pts=[p1,(p1[0]-L*math.cos(a-.5),p1[1]-L*math.sin(a-.5)),(p1[0]-L*math.cos(a+.5),p1[1]-L*math.sin(a+.5))]
    d.polygon(pts,fill=col+(255,),outline=(0,0,0,255))

def make(name,src,crop,lines,deco,zoom=1.0,org=(50,40)):
    W,H=1280,720
    im=Image.open(src).convert("RGB"); im=fit(im,W,H,*crop,zoom=zoom); im=vivid(im,1.7,1.3,1.25); im=vignette(im,0.35).convert("RGBA")
    # HUD fora: cobre o canto superior esquerdo com a própria imagem borrada
    deco(im)
    y=org[1]
    for s_,col,sz in lines:
        text(im,(org[0],y),s_,F(sz),fill=col); y+=sz
    im.convert("RGB").save(f"{OUT}/{name}",quality=93); print(name)

P6="/tmp/6e3/thm/polvo6.png"; P14="/tmp/6e3/thm/polvo14.png"
make("thumb_A_o_que_e_isso.jpg",P6,(0.5,0.5),[("O QUE É",WHITE,130),("ISSO?",GOLD,160)],
     lambda im:(circle(im,700,215,360,175),arrow(im,(360,470),(470,330)),qmark(im,1130,120,80)),zoom=1.0,org=(50,380))
make("thumb_B_3_misterios.jpg",P6,(0.5,0.5),[("3 MISTÉRIOS",WHITE,120),("SEM RESPOSTA",GOLD,120)],
     lambda im:(qmark(im,1130,120,80),),zoom=1.0,org=(50,400))
make("thumb_C_criatura_ou_escultura.jpg",P14,(0.5,0.5),[("CRIATURA",GOLD,150),("OU ESCULTURA?",WHITE,115)],
     lambda im:(circle(im,540,200,420,170,col=GOLD),),zoom=1.0,org=(50,380))
