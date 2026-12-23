from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
SP="/tmp/claude-0/s/669127707055/scratchpad/"; OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-metacritic/thumbnails/"
def base(p):
    im=Image.open(p).convert("RGB").resize((1280,720)); im=ImageEnhance.Color(im).enhance(1.6); im=ImageEnhance.Contrast(im).enhance(1.25)
    v=Image.new("L",(1280,720),0); ImageDraw.Draw(v).ellipse([-300,-200,1580,920],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im,Image.eval(im,lambda x:int(x*0.35)),v)
def txt(d,xy,t,sz,fill,stroke=10,anchor="la"):
    d.text(xy,t,font=ImageFont.truetype(A,sz),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
RED=(230,40,40); Y=(255,214,0); W=(255,255,255)
def a_():
    im=base(SP+"th_m_skyline_noite.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"99",330,W); txt(d,(470,110),"→",200,Y); txt(d,(650,40),"98",330,Y)
    d.line([(40,290),(420,90)],fill=RED,width=28)
    txt(d,(50,420),"GTA 6 PERDEU?",120,W); im.save(OUT+"thumb_A_99_para_98.jpg",quality=92)
def b_():
    im=base(SP+"th_m_neon_rosa.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"UMA ÚNICA",150,W); txt(d,(50,190),"ANÁLISE",240,Y)
    d.ellipse([760,60,1180,480],outline=RED,width=24); txt(d,(970,270),"70",260,RED,anchor="mm"); im.save(OUT+"thumb_B_uma_analise.jpg",quality=92)
def c_():
    im=base(SP+"th_m_ocean_neon.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"PERDEU O",150,W); txt(d,(50,190),"RECORDE?",210,Y)
    txt(d,(50,450),"GTA 6 × OCARINA",95,W); im.save(OUT+"thumb_C_perdeu_o_recorde.jpg",quality=92)
a_();b_();c_()
