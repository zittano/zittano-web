import sys, os, math, subprocess, random
sys.path.insert(0,"/home/claude/scripts")
import cairocffi as cairo
import cine, cool
from cool import punch, shake, flag_wipe, Confetti, word_pop
from cine import ease, vgrad, rect, circ, GOLD, CREMA, SERIF, SANS
W,H,FPS=1080,1920,30
NOCHE=(0.055,0.055,0.13)
ROJO=(0.86,0.22,0.26); VERDE=(0.35,0.85,0.48)
random.seed(9)
DUST=[(random.uniform(0,W),random.uniform(0,H),random.uniform(1.2,3.2),random.uniform(0.25,0.8),random.uniform(10,32)) for _ in range(70)]
OUT="/home/claude/diarias"; os.makedirs(OUT,exist_ok=True)
MITOS=[
 (["TENGO QUE","HABLAR ITALIANO"],["No hay examen de idioma","en la ciudadanía por descendencia"]),
 (["YA ES TARDE","PARA MÍ"],["No hay edad límite:","se puede a cualquier edad"]),
 (["VOY A PERDER","MI NACIONALIDAD"],["Argentina e Italia aceptan","la doble nacionalidad"]),
]
T0=[1.7,5.3,8.9]; SEG=3.6
def line(c,txt,y,size,col,a=1.0,italic=False,font=SERIF):
    c.select_font_face(font,cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); w=c.text_extents(txt)[4]; x=(W-w)/2
    c.set_source_rgba(0,0,0,0.6*a); c.move_to(x+4,y+5); c.show_text(txt)
    c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(txt)
    return x,w
def mito(c,i,t):
    t0=T0[i]; tt=t-t0
    if tt<0 or tt>SEG+0.1: return
    a=ease(tt/0.25)*(1-ease((tt-(SEG-0.25))/0.25))
    # etiqueta
    line(c,f"MITO {i+1}",600,54,ROJO,a,font=SANS)
    ws=[]
    for j,ln in enumerate(MITOS[i][0]):
        ya=760+j*130
        x,w=line(c,ln,ya,84,CREMA,a*ease((tt-0.15-j*0.15)/0.25))
        ws.append((x,w,ya))
    # tachado
    ks=ease((tt-1.1)/0.3)
    if ks>0:
        for x,w,ya in ws:
            c.set_source_rgba(*ROJO,a); c.set_line_width(12)
            c.move_to(x-12,ya-34); c.line_to(x-12+(w+24)*ks,ya-34); c.stroke()
    # sello FALSO
    tf=tt-1.1
    if tf>0:
        s=1.0+1.4*(1-ease(tf/0.28)); af=ease(tf/0.18)*a
        c.save(); c.translate(W/2,1090); c.rotate(-0.08); c.scale(s,s)
        c.select_font_face(SERIF,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(170)
        txt="FALSO"; w=c.text_extents(txt)[4]
        c.set_source_rgba(*ROJO,af); c.set_line_width(12); c.rectangle(-w/2-40,-140,w+80,200); c.stroke()
        c.set_source_rgba(0,0,0,0.5*af); c.move_to(-w/2+5,6+5); c.show_text(txt)
        c.set_source_rgba(*ROJO,af); c.move_to(-w/2,6); c.show_text(txt)
        c.restore()
    # verdad
    for j,ln in enumerate(MITOS[i][1]):
        line(c,ln,1340+j*84,58,GOLD if j==0 else CREMA,a*ease((tt-1.8-j*0.2)/0.3),italic=(j==1))
LOGO=cairo.ImageSurface.create_from_png("/home/claude/logo_dark.png")
LW_=LOGO.get_width()
DUR=16.0; N=int(DUR*FPS)
conf=Confetti(seed=4)
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-vf","vignette=PI/4.6,noise=alls=3:allf=t+u","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f"{OUT}/mitos_tramite_raw.mp4"],stdin=subprocess.PIPE)
HITS=[T0[0]+1.1,T0[1]+1.1,T0[2]+1.1]
for f in range(N):
    t=f/FPS
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    z=1.0+0.045*(t/DUR)
    for tp in HITS+[12.6]: z+=punch(t,tp,0.07)
    sx,sy=0,0
    for th in HITS:
        a_,b_=shake(t,th,12); sx+=a_; sy+=b_
    c.save(); c.translate(W/2+sx,H/2+sy); c.scale(z,z); c.translate(-W/2,-H/2)
    vgrad(c,[(0,NOCHE),(0.5,(0.10,0.12,0.23)),(1,(0.04,0.045,0.10))])
    cine.glow(c,W/2,900,820,(0.9,0.72,0.4),0.10)
    c.save(); c.translate(W/2,1120); c.rotate(-0.14)
    c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC,cairo.FONT_WEIGHT_BOLD); c.set_font_size(300)
    w=c.text_extents("MITOS")[4]; c.set_source_rgba(*CREMA,0.045); c.move_to(-w/2,0); c.show_text("MITOS"); c.restore()
    for x0,y0,r0,a0,sp0 in DUST:
        circ(c,x0+math.sin(t*0.6+y0)*14,(y0-sp0*t)%H,r0,GOLD,a0*0.3)
    flag_wipe(c,t,-0.32,0.5)
    for tf0 in HITS:
        ftt=t-tf0
        if 0<=ftt<0.12: rect(c,0,0,W,H,(1,0.98,0.92),0.5*(1-ftt/0.12))
    if t<12.0:
        fa=1-ease((t-11.5)/0.4)
        if t<1.9: word_pop(c,["3","MITOS"],420,130,t,0.05,hot_idx=1); word_pop(c,["DEL","TRÁMITE"],580,100,t,0.4,hot_idx=1,col=CREMA)
        else:
            c.save()
            word_pop(c,["3","MITOS","DEL","TRÁMITE"],200,60,t,0.05,gap=0.01,hot_idx=1)
            c.restore()
        a0=ease((t-0.8)/0.3)
        for i,colr in enumerate([cool.VERDEIT,cool.BLANCO,cool.ROJO]): rect(c,W/2-180+i*120,(260 if t>=1.9 else 690),120*a0,5,colr,0.95)
        for i in range(3): mito(c,i,t)
    c.restore()
    flag_wipe(c,t,11.9,0.5)
    if t>12.35:
        a=ease((t-12.35)/0.5)
        rect(c,0,0,W,H,(0.03,0.035,0.09),a)
        conf.draw(c,t,12.5,a*0.9)
        word_pop(c,["Dudas","con","tu","caso?"],760,86,t,12.5,gap=0.12,hot_idx=2)
        line(c,"Hacé el TEST GRATIS",900,76,GOLD,a)
        line(c,"en 2 minutos",990,54,CREMA,a,italic=True)
        bw,bh=620,110; bx,by=(W-bw)/2,1060
        c.set_source_rgba(0.35,0.42,0.25,a); c.new_sub_path(); rr=26
        c.arc(bx+bw-rr,by+rr,rr,-math.pi/2,0); c.arc(bx+bw-rr,by+bh-rr,rr,0,math.pi/2)
        c.arc(bx+rr,by+bh-rr,rr,math.pi/2,math.pi); c.arc(bx+rr,by+rr,rr,math.pi,1.5*math.pi); c.close_path(); c.fill()
        c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
        tb="zittano.com.ar/test"; w=c.text_extents(tb)[4]
        c.set_source_rgba(1,1,1,a); c.move_to((W-w)/2,by+70); c.show_text(tb)
        a2=ease((t-13.2)/0.4)
        if a2>0:
            tgt=520.0; sc=tgt/LW_
            c.save(); c.translate((W-tgt)/2,1250+(1-a2)*24); c.scale(sc,sc)
            c.set_source_surface(LOGO,0,0); c.get_source().set_filter(cairo.FILTER_BEST)
            c.paint_with_alpha(a2); c.restore()
    for i,col in enumerate([(0,0.57,0.27),(1,1,1),(0.81,0.17,0.22)]): rect(c,i*W/3,0,W/3,12,col)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(28)
    tw="Z I T T A N O"; w=c.text_extents(tw)[4]
    c.set_source_rgba(*CREMA,0.55); c.move_to(W-w-40,70); c.show_text(tw)
    fo=max(0.0,(t-(DUR-0.4))/0.4)
    if fo>0: rect(c,0,0,W,H,(0,0,0),fo)
    p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); p.wait()
print("mitos ok")
