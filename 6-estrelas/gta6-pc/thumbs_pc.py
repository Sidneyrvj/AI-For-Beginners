from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
SP="/tmp/claude-0/s/669127707055/scratchpad/"; OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-pc/thumbnails/"
def base(p):
    im=Image.open(p).convert("RGB").resize((1280,720)); im=ImageEnhance.Color(im).enhance(1.6); im=ImageEnhance.Contrast(im).enhance(1.25)
    v=Image.new("L",(1280,720),0); ImageDraw.Draw(v).ellipse([-300,-200,1580,920],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im,Image.eval(im,lambda x:int(x*0.35)),v)
def txt(d,xy,t,sz,fill,stroke=10,anchor="la"):
    d.text(xy,t,font=ImageFont.truetype(A,sz),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
RED=(230,40,40); Y=(255,214,0); W=(255,255,255)
def a_():
    im=base(SP+"th_pc_a.png"); d=ImageDraw.Draw(im)
    txt(d,(50,30),"GTA 6",170,W); txt(d,(50,190),"NO PC",300,Y)
    d.ellipse([840,330,1210,700],outline=RED,width=26); txt(d,(1025,525),"?",340,RED,anchor="mm"); im.save(OUT+"thumb_A_gta6_no_pc.jpg",quality=92)
def b_():
    im=base(SP+"th_pc_b.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"SEM",150,W); txt(d,(50,180),"DATA",300,RED)
    d.line([(40,500),(560,260)],fill=RED,width=1); txt(d,(50,500),"SÓ RUMOR",115,Y); im.save(OUT+"thumb_B_sem_data.jpg",quality=92)
def c_():
    im=base(SP+"th_pc_c.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"RDR2 NO PC:",120,W); txt(d,(50,170),"1 MÊS",270,Y); txt(d,(50,480),"DE AVISO",150,W)
    d.rectangle([50,440,640,462],fill=RED); im.save(OUT+"thumb_C_1_mes_de_aviso.jpg",quality=92)
a_();b_();c_()
