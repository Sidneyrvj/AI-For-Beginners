from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-justice-trilha/thumbnails/"
def base(p):
    im=Image.open(p).convert("RGB").resize((1280,720))
    im=ImageEnhance.Color(im).enhance(1.6); im=ImageEnhance.Contrast(im).enhance(1.25)
    v=Image.new("L",(1280,720),0); d=ImageDraw.Draw(v); d.ellipse([-300,-200,1580,920],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im,Image.eval(im,lambda x:int(x*0.35)),v)
def txt(d,xy,t,sz,fill,stroke=10):
    f=ImageFont.truetype(A,sz); d.text(xy,t,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor="la")
def waves(d,x,y,col):
    import math
    for i in range(14):
        h=40+int(150*abs(math.sin(i*0.7))); d.rounded_rectangle([x+i*26,y-h//2,x+i*26+16,y+h//2],radius=8,fill=col,outline=(0,0,0),width=4)
def A_():
    im=base("/tmp/6e3/out/fj/th_jet.png"); d=ImageDraw.Draw(im)
    txt(d,(50,60),"A MÚSICA",170,(255,255,255)); txt(d,(50,240),"REAGE?",190,(255,214,0))
    waves(d,60,560,(230,40,40)); im.save(OUT+"thumb_A_a_musica_reage.jpg",quality=92)
def B_():
    im=base("/tmp/6e3/out/fj/th_marina.png"); d=ImageDraw.Draw(im)
    txt(d,(50,50),"TRILHA QUE",150,(255,255,255)); txt(d,(50,205),"MUDA",230,(255,214,0))
    d.ellipse([860,180,1180,500],outline=(230,40,40),width=22); txt(d,(955,190),"?",280,(230,40,40),stroke=12)
    im.save(OUT+"thumb_B_trilha_que_muda.jpg",quality=92)
def C_():
    im=base("/tmp/6e3/out/fj/th_temp.png"); d=ImageDraw.Draw(im)
    txt(d,(50,60),"2 ANOS",230,(255,214,0)); txt(d,(50,290),"DE MÚSICA",140,(255,255,255))
    waves(d,60,560,(255,214,0)); im.save(OUT+"thumb_C_dois_anos.jpg",quality=92)
A_();B_();C_()
