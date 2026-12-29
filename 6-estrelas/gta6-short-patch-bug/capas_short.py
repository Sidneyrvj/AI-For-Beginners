from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import subprocess
A="/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"; O="/home/user/AI-For-Beginners/6-estrelas/gta6-short-patch-bug/capas/"; SP="/tmp/claude-0/s/669127707055/scratchpad/"
RED=(232,36,36); Y=(255,210,0); W=(255,255,255)
def frame(clip,ss,xf):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(ss),"-i",f"/tmp/6e3/rad/{clip}.mp4","-frames:v","1",SP+"cv.png"])
    im=Image.open(SP+"cv.png").convert("RGB"); im=im.resize((int(1920*1920/1080),1920),Image.LANCZOS); x=int((im.width-1080)*xf); im=im.crop((x,0,x+1080,1920))
    im=ImageEnhance.Color(im).enhance(1.5); im=ImageEnhance.Contrast(im).enhance(1.2)
    g=Image.new("L",(1080,1920),0); d=ImageDraw.Draw(g)
    for y in range(1920): d.line([0,y,1080,y],fill=int(max(0,(y-900)/1020)**1.2*200)+int(max(0,(450-y)/450)*110))
    return Image.composite(Image.new("RGB",(1080,1920),(0,0,0)),im,g)
def t(d,xy,s,sz,fill,stroke=12): d.text(xy,s,font=ImageFont.truetype(A,sz),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor="mm")
def a_():
    im=frame("s_picape_ponte",6,0.5); d=ImageDraw.Draw(im)
    t(d,(540,1180),"MISSÃO",250,W); t(d,(540,1420),"DUPLICADA",230,Y)
    d.ellipse([160,150,920,560],outline=RED,width=0); t(d,(540,290),"O JOGO",190,W); t(d,(540,470),"FECHAVA",190,RED)
    im.save(O+"capa_A_missao_duplicada.jpg",quality=92)
def b_():
    im=frame("s_sedan_derrapa",8,0.5); d=ImageDraw.Draw(im)
    t(d,(540,1030),"2 × A MESMA",130,W); t(d,(540,1290),"MISSÃO?",280,Y); 
    d.rounded_rectangle([250,1530,830,1640],radius=18,outline=RED,width=10,fill=(14,15,20)); t(d,(540,1585),"REPORTADO",90,RED,stroke=0)
    t(d,(540,300),"O BUG QUE",170,W); t(d,(540,470),"TRAVAVA O GTA 6",120,Y)
    im.save(O+"capa_B_2x_missao.jpg",quality=92)
a_(); b_()
im=Image.new("RGB",(1080,960))
for i,f in enumerate(["capa_A_missao_duplicada.jpg","capa_B_2x_missao.jpg"]): im.paste(Image.open(O+f).resize((540,960)),(i*540,0))
im.save(SP+"capas_prev.jpg",quality=85)
