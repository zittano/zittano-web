import sys, os, math, subprocess
sys.path.insert(0,"/home/claude/scripts")
import cairocffi as cairo
import cine, cool
from cool import punch, shake, flag_wipe, Confetti, word_pop
from cine import ease, vgrad, rect, circ, GOLD, CREMA, SERIF, SANS
W,H,FPS=1080,1920,30
NOCHE=(0.055,0.055,0.13)
VERDE=(0.22,0.62,0.33)
import random as _r
_r.seed(9)
DUST=[(_r.uniform(0,1080),_r.uniform(0,1920),_r.uniform(1.2,3.2),_r.uniform(0.25,0.8),_r.uniform(10,32)) for _ in range(70)]
OUT="/home/claude/diarias"; os.makedirs(OUT,exist_ok=True)

def text_c(c,txt,y,size,col,a=1.0,italic=False,font=SERIF,sp=0,x=None):
    c.select_font_face(font,cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    if sp:
        wids=[c.text_extents(ch)[4] for ch in txt]; tot=sum(wids)+sp*(len(txt)-1)
        xx=(W-tot)/2
        for ch,wd in zip(txt,wids):
            c.set_source_rgba(0,0,0,0.55*a); c.move_to(xx+3,y+4); c.show_text(ch)
            c.set_source_rgba(*col,a); c.move_to(xx,y); c.show_text(ch)
            xx+=wd+sp
        return
    w=c.text_extents(txt)[4]
    px=(W-w)/2 if x is None else x
    c.set_source_rgba(0,0,0,0.55*a); c.move_to(px+4,y+5); c.show_text(txt)
    c.set_source_rgba(*col,a); c.move_to(px,y); c.show_text(txt)

def nodo(c,x,y,r,label,sub,lit,a=1.0,italia=False):
    # circulo
    c.set_source_rgba(0,0,0,0.4*a); c.arc(x+5,y+6,r,0,2*math.pi); c.fill()
    base=(0.13,0.16,0.28)
    col=VERDE if lit else base
    c.set_source_rgba(*col,a); c.arc(x,y,r,0,2*math.pi); c.fill()
    c.set_source_rgba(*(GOLD if lit else (0.35,0.38,0.5)),a); c.set_line_width(5); c.arc(x,y,r,0,2*math.pi); c.stroke()
    if italia:
        # banderita arriba del nodo
        bw,bh=84,56; bx,by=x-bw/2,y-r-bh-16
        for i,cc in enumerate([(0,0.57,0.27),(1,1,1),(0.81,0.17,0.22)]):
            c.set_source_rgba(*cc,a); c.rectangle(bx+i*bw/3,by,bw/3,bh); c.fill()
        c.set_source_rgba(0,0,0,0.3*a); c.set_line_width(2); c.rectangle(bx,by,bw,bh); c.stroke()
    c.select_font_face(SERIF,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(52); w=c.text_extents(label)[4]
    c.set_source_rgba(*(CREMA if lit else (0.75,0.77,0.85)),a); c.move_to(x-w/2,y+16); c.show_text(label)
    if sub:
        c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(30); w=c.text_extents(sub)[4]
        c.set_source_rgba(*GOLD,0.9*a); c.move_to(x-w/2,y+r+44); c.show_text(sub)
    if lit:
        # check
        c.set_source_rgba(1,1,1,a); c.set_line_width(10)
        cx,cy=x+r*0.72,y-r*0.72
        c.set_source_rgba(*VERDE,a); c.arc(cx,cy,26,0,2*math.pi); c.fill()
        c.set_source_rgba(1,1,1,a); c.new_path()
        c.move_to(cx-12,cy); c.line_to(cx-3,cy+10); c.line_to(cx+13,cy-10); c.stroke()
        import math as _m
        for kk in range(8):
            ang=kk*_m.pi/4
            rr2=34+26*a
            c.set_source_rgba(*GOLD,max(0,0.9-a*0.9))
            c.arc(cx+_m.cos(ang)*rr2,cy+_m.sin(ang)*rr2,3.5,0,2*_m.pi); c.fill()

def card(c,x,y,w,h,big,sub,a,tn):
    # tarjeta con numero gigante
    c.set_source_rgba(0,0,0,0.45*a); c.new_path(); rr=34
    def rrect(xx,yy,ww,hh):
        c.new_sub_path()
        c.arc(xx+ww-rr,yy+rr,rr,-math.pi/2,0); c.arc(xx+ww-rr,yy+hh-rr,rr,0,math.pi/2)
        c.arc(xx+rr,yy+hh-rr,rr,math.pi/2,math.pi); c.arc(xx+rr,yy+rr,rr,math.pi,1.5*math.pi); c.close_path()
    rrect(x+6,y+8,w,h); c.fill()
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,0.16,0.19,0.33,a); g.add_color_stop_rgba(1,0.10,0.12,0.24,a)
    rrect(x,y,w,h); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*GOLD,0.9*a); c.set_line_width(4); c.stroke()
    s=1.0+0.35*(1-ease(tn/0.35))
    c.save(); c.translate(W/2,y+h*0.47); c.scale(s,s)
    c.select_font_face(SERIF,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(104)
    bw=c.text_extents(big)[4]
    c.set_source_rgba(0,0,0,0.55*a); c.move_to(-bw/2+4,6+30); c.show_text(big)
    c.set_source_rgba(*GOLD,a); c.move_to(-bw/2,30); c.show_text(big)
    c.restore()
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(37)
    sw=c.text_extents(sub)[4]
    if sw>W-260:
        c.set_font_size(37*(W-260)/sw); sw=c.text_extents(sub)[4]
    c.set_source_rgba(*CREMA,0.95*a); c.move_to((W-sw)/2,y+h-38); c.show_text(sub)

def caso(c,t0,t,titulo,nodes):
    a=ease((t-t0)/0.5)
    if a<=0: return
    text_c(c,titulo,420,54,GOLD,a,italic=True)
    ys=[500,820,1140]; GAP=1.4
    for i,(big,sub) in enumerate(nodes):
        tn=t-(t0+0.4+i*GAP)
        if tn<0: continue
        an=ease(tn/0.4)
        card(c,90,ys[i],W-180,270,big,sub,min(a,an),tn)
    tf=t-(t0+0.4+2*GAP+1.2)
    if tf>0:
        af=ease(tf/0.35); s=1.0+1.6*(1-ease(tf/0.4))
        c.save(); c.translate(W/2,1650); c.rotate(-0.06); c.scale(s,s)
        c.select_font_face(SERIF,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(84)
        txt="ES TU HISTORIA"; w=c.text_extents(txt)[4]
        c.set_source_rgba(*VERDE,af); c.set_line_width(7)
        c.rectangle(-w/2-34,-68,w+68,102); c.stroke()
        c.set_source_rgba(0,0,0,0.5*af); c.move_to(-w/2+3,9); c.show_text(txt)
        c.set_source_rgba(0.35,0.85,0.48,af); c.move_to(-w/2,6); c.show_text(txt)
        c.restore()
        cine.glow(c,W/2,1650,240,(0.3,0.8,0.42),0.25*af)
        conf.draw(c,t,t0+0.4+2*GAP+1.2,min(1,af)*0.95)

LOGO=cairo.ImageSurface.create_from_png("/home/claude/logo_dark.png")
LW_,LH_=LOGO.get_width(),LOGO.get_height()
DUR=14.5; N=int(DUR*FPS)
conf=Confetti(seed=4)
conf2=Confetti(seed=11)
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-vf","vignette=PI/4.6,noise=alls=3:allf=t+u","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f"{OUT}/datos_inmigracion2_raw.mp4"],stdin=subprocess.PIPE)

for f in range(N):
    t=f/FPS
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    z=1.0+0.045*(t/DUR)
    for tp in (1.4,2.8,4.2,5.4):
        z+=punch(t,tp,0.07)
    # la camara baja siguiendo el arbol en cada caso
    cyf=H/2
    sxx,syy=shake(t,5.4,10); sxx2,syy2=shake(t,12.0,10)
    c.save(); c.translate(W/2+sxx+sxx2,H/2+syy+syy2); c.scale(z,z); c.translate(-W/2,-cyf)
    vgrad(c,[(0,NOCHE),(0.5,(0.10,0.12,0.23)),(1,(0.04,0.045,0.10))])
    cine.glow(c,W/2,900,820,(0.9,0.72,0.4),0.10)
    c.save(); c.translate(W/2,1120); c.rotate(-0.14)
    c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC,cairo.FONT_WEIGHT_BOLD); c.set_font_size(260)
    _w=c.text_extents("ITALIANOS")[4]
    c.set_source_rgba(*CREMA,0.045); c.move_to(-_w/2,0); c.show_text("ITALIANOS")
    c.restore()
    for x0,y0,r0,a0,sp0 in DUST:
        yD=(y0-sp0*t)%H; xD=x0+math.sin(t*0.6+y0)*14
        circ(c,xD,yD,r0,GOLD,a0*0.3)
    sxL=((t*0.14)%1.4-0.2)*W*1.6
    gL=cairo.LinearGradient(sxL-280,0,sxL+280,H*0.3)
    gL.add_color_stop_rgba(0,1,0.95,0.8,0); gL.add_color_stop_rgba(0.5,1,0.95,0.8,0.05); gL.add_color_stop_rgba(1,1,0.95,0.8,0)
    c.set_source(gL); c.rectangle(0,0,W,H); c.fill()
    flag_wipe(c,t,-0.32,0.5)
    for tf0 in (1.4,2.8,4.2,5.4):
        ftt=t-tf0
        if 0<=ftt<0.12: rect(c,0,0,W,H,(1,0.98,0.92),0.5*(1-ftt/0.12))
    word_pop(c,["3","DATOS","QUE","NO","SABÍAS"],175,60,t,0.05)
    word_pop(c,["DE","LOS","ITALIANOS","EN","ARGENTINA"],255,48,t,0.35,hot_idx=2)
    a0=ease((t-0.8)/0.3)
    for i,colr in enumerate([cool.VERDEIT,cool.BLANCO,cool.ROJO]):
        rect(c,W/2-180+i*120,290,120*a0,5,colr,0.95)
    caso(c,1.0,t,"Argentina, 1857–1940",[("3 MILLONES","casi: los que llegaron de Italia"),("45%","de los inmigrantes eran italianos"),("1882","La Boca se declaró república genovesa")])
    c.restore()
    flag_wipe(c,t,10.6,0.5)
    if t>11.05:
        a=ease((t-10.9)/0.6)
        rect(c,0,0,W,H,(0.03,0.035,0.09),a)
        text_c(c,"Dudas con tu caso?",760,66,CREMA,a)
        text_c(c,"Hacé el TEST GRATIS",880,76,GOLD,a)
        text_c(c,"en 2 minutos",975,54,CREMA,a,italic=True)
        # boton
        bw,bh=620,110; bx,by=(W-bw)/2,1060
        c.set_source_rgba(0.35,0.42,0.25,a)
        c.new_sub_path(); rr=26
        c.arc(bx+bw-rr,by+rr,rr,-math.pi/2,0); c.arc(bx+bw-rr,by+bh-rr,rr,0,math.pi/2)
        c.arc(bx+rr,by+bh-rr,rr,math.pi/2,math.pi); c.arc(bx+rr,by+rr,rr,math.pi,1.5*math.pi)
        c.close_path(); c.fill()
        c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
        tb="zittano.com.ar/test"; w=c.text_extents(tb)[4]
        c.set_source_rgba(1,1,1,a); c.move_to((W-w)/2,by+70); c.show_text(tb)
        ksh=((t-10.9)*0.7)%1.3
        shx=bx-150+(bw+300)*ksh
        c.save(); c.rectangle(bx,by,bw,bh); c.clip()
        gsh=cairo.LinearGradient(shx-80,0,shx+80,0)
        gsh.add_color_stop_rgba(0,1,1,1,0); gsh.add_color_stop_rgba(0.5,1,1,0.9,0.25*a); gsh.add_color_stop_rgba(1,1,1,1,0)
        c.set_source(gsh); c.rectangle(bx,by,bw,bh); c.fill(); c.restore()
        tgt=520.0; sc=tgt/LW_
        c.save(); c.translate((W-tgt)/2,1250+(1-a)*24); c.scale(sc,sc)
        c.set_source_surface(LOGO,0,0); c.get_source().set_filter(cairo.FILTER_BEST)
        c.paint_with_alpha(a); c.restore()
    for i,col in enumerate([(0,0.57,0.27),(1,1,1),(0.81,0.17,0.22)]): rect(c,i*W/3,0,W/3,12,col)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(28)
    tw="Z I T T A N O"; w=c.text_extents(tw)[4]
    c.set_source_rgba(*CREMA,0.55); c.move_to(W-w-40,70); c.show_text(tw)
    fo=max(0.0,(t-(DUR-0.4))/0.4)
    if fo>0: rect(c,0,0,W,H,(0,0,0),fo)
    p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); p.wait()
print("datos ok")
