import math, random
import cairocffi as cairo
import cine
from cine import ease, rect, circ, GOLD, CREMA, SERIF, SANS
W,H=1080,1920
VERDEIT=(0.0,0.57,0.27); BLANCO=(0.99,0.98,0.96); ROJO=(0.81,0.17,0.22)

def punch(t,t0,amp=0.14,dur=0.35):
    """zoom punch: escala extra que decae"""
    tt=t-t0
    if tt<0 or tt>dur: return 0.0
    return amp*(1-ease(tt/dur))

def shake(t,t0,amp=18,dur=0.25):
    tt=t-t0
    if tt<0 or tt>dur: return (0,0)
    k=(1-tt/dur)*amp
    return (math.sin(tt*123)*k, math.cos(tt*97)*k*0.7)

def flag_wipe(c,t,t0,dur=0.55):
    """3 barras tricolor que barren vertical; devuelve True si tapa todo"""
    tt=(t-t0)/dur
    if tt<0 or tt>1.3: return
    for i,col in enumerate([VERDEIT,BLANCO,ROJO]):
        k=ease(min(max(tt*1.6-i*0.18,0),1))
        k2=ease(min(max((tt-0.45)*1.6-i*0.18,0),1))
        y0=-H+k*H*2.2; hh=H
        c.set_source_rgb(*col)
        c.rectangle(i*W/3,y0-(k2*H*2.2),W/3,H*2.2)
        c.fill()

def echo_text(c,txt,y,size,col,a=1.0,font=SERIF,italic=False):
    """texto gigante con ecos de contorno detras"""
    c.select_font_face(font,cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    w=c.text_extents(txt)[4]
    x=(W-w)/2
    for off,aa in ((14,0.12),(8,0.22)):
        c.move_to(x+off,y+off)
        c.text_path(txt)
        c.set_source_rgba(*GOLD,aa*a); c.set_line_width(2.5); c.stroke()
    c.set_source_rgba(0,0,0,0.6*a); c.move_to(x+5,y+6); c.show_text(txt)
    c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(txt)
    return w

def sticker(c,txt,cx,cy,rot,t,t0,hot=True,size=40):
    """chip tipo sticker que cae con rebote y queda rotado"""
    tt=t-t0
    if tt<0: return
    k=ease(tt/0.35)
    drop=(1-k)*(-220)
    s=1.0+0.5*(1-ease(tt/0.4))
    wob=0.018*math.sin((t-t0)*3.1+cx)
    c.save(); c.translate(cx,cy+drop); c.rotate(rot+wob); c.scale(s,s)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    w=c.text_extents(txt)[4]
    bw,bh=w+70,size*2.0; rr=bh/2
    c.new_sub_path(); c.arc(bw/2-rr,0,rr,-math.pi/2,math.pi/2); c.arc(-bw/2+rr,0,rr,math.pi/2,1.5*math.pi); c.close_path()
    c.set_source_rgba(0,0,0,0.45*k); c.save(); c.translate(5,7); c.fill_preserve(); c.restore()
    if hot: c.set_source_rgba(*GOLD,0.97*k)
    else: c.set_source_rgba(0.98,0.96,0.92,0.97*k)
    c.fill_preserve()
    c.set_source_rgba(0.1,0.1,0.15,0.9*k); c.set_line_width(3); c.stroke()
    c.set_source_rgba(0.08,0.08,0.14,k); c.move_to(-w/2,size*0.36); c.show_text(txt)
    c.restore()

class Confetti:
    def __init__(self,n=90,seed=3):
        random.seed(seed)
        self.parts=[(random.uniform(0,W),random.uniform(-0.2,1.0),random.uniform(140,340),
                     random.uniform(-80,80),random.choice([VERDEIT,BLANCO,ROJO,GOLD]),
                     random.uniform(10,22),random.uniform(2,7)) for _ in range(n)]
    def draw(self,c,t,t0,a=1.0):
        tt=t-t0
        if tt<0: return
        for x0,ph,vy,vx,col,sz,rs in self.parts:
            y=-60+ (vy*(tt+ph))%(H+300)
            x=x0+vx*math.sin((tt+ph)*1.3)
            ang=(tt+ph)*rs
            c.save(); c.translate(x,y); c.rotate(ang)
            c.set_source_rgba(*col,0.92*a)
            c.rectangle(-sz/2,-sz/4,sz,sz/2); c.fill()
            c.restore()

def word_pop(c,words,y,size,t,t0,gap=0.14,col=CREMA,hot_idx=None,font=SERIF):
    """palabras que aparecen una por una con pop, centradas como linea"""
    c.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    sp=size*0.26
    ws=[c.text_extents(wd)[4] for wd in words]
    tot=sum(ws)+sp*(len(words)-1)
    x=(W-tot)/2
    for i,(wd,wl) in enumerate(zip(words,ws)):
        tt=t-(t0+i*gap)
        if tt>0:
            k=ease(tt/0.18); s=1.0+0.8*(1-ease(tt/0.25))
            cx=x+wl/2
            c.save(); c.translate(cx,y); c.scale(s,s); c.translate(-cx,-y)
            cc=GOLD if (hot_idx is not None and i==hot_idx) else col
            c.set_source_rgba(0,0,0,0.6*k); c.move_to(x+4,y+5); c.show_text(wd)
            c.set_source_rgba(*cc,k); c.move_to(x,y); c.show_text(wd)
            c.restore()
        x+=wl+sp
