from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
SP="/tmp/claude-0/s/669127707055/scratchpad/"; OUT="/home/user/AI-For-Beginners/6-estrelas/gta6-expansao-rumor/thumbnails/"
def base(p):
    im=Image.open(p).convert("RGB").resize((1280,720)); im=ImageEnhance.Color(im).enhance(1.6); im=ImageEnhance.Contrast(im).enhance(1.25)
    v=Image.new("L",(1280,720),0); ImageDraw.Draw(v).ellipse([-300,-200,1580,920],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im,Image.eval(im,lambda x:int(x*0.35)),v)
def txt(d,xy,t,sz,fill,stroke=10,anchor="la"):
    d.text(xy,t,font=ImageFont.truetype(A,sz),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
RED=(230,40,40); Y=(255,214,0); W=(255,255,255)
def a_():
    im=base(SP+"th_ex_a.png"); d=ImageDraw.Draw(im)
    txt(d,(50,30),"5 CAPÍTULOS",170,W); txt(d,(50,200),"NOVOS?",300,Y)
    d.rectangle([800,60,1230,210],outline=RED,width=14); txt(d,(1015,138),"RUMOR",120,RED,anchor="mm"); im.save(OUT+"thumb_A_5_capitulos_rumor.jpg",quality=92)
def b_():
    im=base(SP+"th_ex_b.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"BOA",200,W); txt(d,(50,230),"DEMAIS?",250,Y)
    txt(d,(50,500),"EU CONFERI",120,W); im.save(OUT+"thumb_B_boa_demais.jpg",quality=92)
def c_():
    im=base(SP+"th_ex_c.png"); d=ImageDraw.Draw(im)
    txt(d,(50,40),"5 SINAIS",230,Y); txt(d,(50,290),"DE VAZAMENTO",130,W); txt(d,(50,440),"FALSO",200,RED); im.save(OUT+"thumb_C_5_sinais.jpg",quality=92)
a_();b_();c_()
