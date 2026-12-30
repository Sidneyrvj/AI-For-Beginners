from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-sixm/thumbnails/"; os.makedirs(OUT,exist_ok=True) if (os:=__import__("os")) else 0
def base(p):
    im=Image.open(p).convert("RGB").resize((1280,720)); im=ImageEnhance.Color(im).enhance(1.5); im=ImageEnhance.Contrast(im).enhance(1.3)
    v=Image.new("L",(1280,720),0); ImageDraw.Draw(v).ellipse([-300,-200,1580,920],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im,Image.eval(im,lambda x:int(x*0.35)),v)
def txt(d,xy,t,sz,fill,stroke=10,anchor="la"): d.text(xy,t,font=ImageFont.truetype(A,sz),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
RED=(230,40,40); Y=(255,214,0); W=(255,255,255); T=(86,214,200)
im=base("/tmp/6e3/chk/th_sixm_a.png"); d=ImageDraw.Draw(im)
txt(d,(50,30),"SIXM",330,W); txt(d,(60,330),"= FIVEM?",190,Y); im.save(OUT+"thumb_A_sixm_fivem.jpg",quality=92)
im=base("/tmp/6e3/chk/th_sixm_b.png"); d=ImageDraw.Draw(im)
txt(d,(50,40),"O QUE NÃO",190,W); txt(d,(50,230),"ESTÁ ESCRITO",170,Y); d.rectangle([50,470,520,600],outline=RED,width=12); txt(d,(285,535),"SIXM",110,RED,anchor="mm"); im.save(OUT+"thumb_B_nao_escrito.jpg",quality=92)
im=base("/tmp/6e3/chk/th_sixm_c.png"); d=ImageDraw.Draw(im)
txt(d,(50,40),"SÓ UM",200,W); txt(d,(50,240),"PEDIDO",270,Y); txt(d,(50,520),"DE MARCA?",150,T); im.save(OUT+"thumb_C_pedido_marca.jpg",quality=92)
