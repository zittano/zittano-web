import cairocffi as cairo, math, subprocess, os, sys, random
W,H,FPS=1080,1920,30
OUT="/home/claude/cine"; os.makedirs(OUT,exist_ok=True)
SERIF="Gelasio"; SANS="DM Sans"
INK=(0.07,0.06,0.10); GOLD=(0.95,0.78,0.42); CREMA=(0.984,0.965,0.925)
def ease(x): x=max(0.0,min(1.0,x)); return x*x*(3-2*x)
def vgrad(c,stops,y0=0,y1=H,x=0,w=W):
    g=cairo.LinearGradient(0,y0,0,y1)
    for p,col in stops: g.add_color_stop_rgb(p,*col)
    c.set_source(g); c.rectangle(x,y0,w,y1-y0); c.fill()
def glow(c,x,y,r,col,a=1.0):
    g=cairo.RadialGradient(x,y,0,x,y,r)
    g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0)
    c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
def poly(c,pts,col,a=1):
    c.set_source_rgba(*col,a); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.fill()
def rect(c,x,y,w,h,col,a=1): c.set_source_rgba(*col,a); c.rectangle(x,y,w,h); c.fill()
def circ(c,x,y,r,col,a=1): c.set_source_rgba(*col,a); c.arc(x,y,r,0,2*math.pi); c.fill()
def rrect(c,x,y,w,h,r,col,a=1):
    c.set_source_rgba(*col,a); c.new_sub_path()
    c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); c.fill()

def caption(c,spec,t,y=1430,size=64):
    a=ease(t/0.5)
    if a<=0: return
    lines=[]
    for ln in spec.split("|"):
        segs=[]
        for i,part in enumerate(ln.split("*")):
            if part: segs.append((part,i%2==1))
        lines.append(segs)
    c.set_font_size(size); lh=size*1.3
    dy=(1-a)*24
    for i,segs in enumerate(lines):
        wsum=0
        for txt,g in segs:
            c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC if g else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
            wsum+=c.text_extents(txt)[4]
        x=(W-wsum)/2; yy=y+i*lh+dy
        for txt,g in segs:
            c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC if g else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
            # soft shadow
            c.set_source_rgba(0,0,0,0.55*a); c.move_to(x+3,yy+4); c.show_text(txt)
            c.set_source_rgba(*(GOLD if g else CREMA),a); c.move_to(x,yy); c.show_text(txt)
            x+=c.text_extents(txt)[4]

def cam(c,t,d,z0=1.0,z1=1.06,px=0,py=0):
    k=t/max(d,0.01); z=z0+(z1-z0)*k
    c.translate(W/2+px*k,H/2+py*k); c.scale(z,z); c.translate(-W/2,-H/2)

def walker(c,x,y,s,t,walk=True,flip=False,hat=True,case=True,col=INK,a=1):
    """silhouette traveller, feet at (x,y)"""
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s)
    swing=math.sin(t*9) if walk else 0
    bob=abs(math.cos(t*9))*8 if walk else 0
    c.set_source_rgba(*col,a)
    # legs
    for d_ in (1,-1):
        c.save(); c.translate(0,-150); c.rotate(swing*0.35*d_)
        c.rectangle(-16,0,32,155); c.fill(); c.restore()
    # body coat
    poly(c,[(-52,-150),(-44,-360-bob),(44,-360-bob),(56,-150)],col,a)
    # head + cap
    circ(c,0,-408-bob,44,col,a)
    poly(c,[(-50,-428-bob),(54,-428-bob),(40,-452-bob),(-40,-452-bob)],col,a) if hat else None
    # arm + suitcase
    c.save(); c.translate(34,-330-bob); c.rotate(0.12+swing*0.18)
    c.rectangle(-11,0,22,130); c.fill()
    if case: rrect(c,-58,118,112,84,10,col,a)
    c.restore(); c.restore()

def birds(c,t,n=5,y0=350):
    c.set_line_width(5); c.set_source_rgba(*INK,0.8)
    for i in range(n):
        random.seed(i*7); bx=(random.random()*W+t*30)%(W+200)-100; by=y0+random.random()*220+math.sin(t*2+i)*10
        s=10+random.random()*8; f=math.sin(t*7+i)*0.4
        for d_ in (-1,1):
            c.move_to(bx,by); c.curve_to(bx+d_*s*0.5,by-s*(0.7+f),bx+d_*s,by-s*(0.7+f),bx+d_*s*1.4,by-s*0.2)
        c.stroke()

def grain_pass(src,dst):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",src,
      "-vf","eq=saturation=1.08:contrast=1.04,vignette=PI/4.6,noise=alls=5:allf=t+u",
      "-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",dst],check=True)

def sky_sunset(c,t):
    vgrad(c,[(0,(0.09,0.07,0.16)),(0.35,(0.42,0.14,0.20)),(0.62,(0.86,0.38,0.18)),(0.82,(0.99,0.72,0.35))],0,1250)
    glow(c,540,1120,620,(1.0,0.78,0.40),0.85)
    circ(c,540,1115,108,(1.0,0.92,0.72))
    # clouds
    for i,(cy,cw,aa) in enumerate([(430,340,0.16),(620,520,0.20),(800,420,0.16)]):
        cx=(i*380+t*8)%(W+600)-300
        c.save(); c.translate(cx,cy); c.scale(1,0.22); circ(c,0,0,cw,(1,0.85,0.65),aa); c.restore()

def s1(c,t,d):
    cam(c,t,d,1.0,1.08)
    sky_sunset(c,t)
    # far hills
    poly(c,[(0,1130),(260,980),(560,1110),(830,1000),(1080,1090),(1080,1920),(0,1920)],(0.30,0.12,0.16))
    # village silhouette ridge
    base=1240
    poly(c,[(0,base),(1080,base),(1080,1920),(0,1920)],(0.12,0.07,0.12))
    sil=(0.12,0.07,0.12)
    for hx,hw,hh in [(60,180,120),(290,150,95),(640,200,130),(900,160,100)]:
        rect(c,hx,base-hh,hw,hh,sil); poly(c,[(hx-14,base-hh),(hx+hw/2,base-hh-56),(hx+hw+14,base-hh)],sil)
    rect(c,480,base-300,86,300,sil); poly(c,[(468,base-300),(523,base-370),(578,base-300)],sil)
    circ(c,523,base-250,20,(1.0,0.82,0.45),0.9)  # lit bell window
    for wx,wy in [(120,base-70),(700,base-80),(950,base-60)]: rect(c,wx,wy,26,34,(1.0,0.78,0.40),0.85)
    birds(c,t)
    poly(c,[(0,1500),(1080,1560),(1080,1920),(0,1920)],(0.16,0.09,0.14))
    x=140+ease(t/(d-0.8))*520
    glow(c,x,1330,240,(1.0,0.75,0.40),0.30)
    walker(c,x,1565,1.05,t,walk=t<d-1.2)

def s2(c,t,d):
    cam(c,t,d,1.06,1.0)
    sky_sunset(c,t)
    poly(c,[(0,1290),(1080,1210),(1080,1920),(0,1920)],(0.15,0.08,0.13))
    # cypresses
    for cx,ch in [(110,330),(205,260),(930,360)]:
        c.save(); c.translate(cx,1290); c.scale(1,1)
        poly(c,[(-34,0),(0,-ch),(34,0)],(0.08,0.05,0.10)); c.restore()
    # mother in doorway glow
    glow(c,780,1170,260,(1.0,0.75,0.40),0.8)
    rect(c,690,960,190,330,(0.08,0.05,0.10))
    rect(c,718,990,134,300,(1.0,0.80,0.45),0.75)
    c.set_source_rgba(0.1,0.05,0.08,1)
    circ(c,785,1120,30,(0.1,0.05,0.08)); poly(c,[(755,1290),(760,1150),(810,1150),(815,1290)],(0.1,0.05,0.08))
    # nonno waving
    c.save(); c.translate(330,1565); c.scale(1.15,1.15); c.translate(-330,-1565);
    walker(c,330,1565,1.0,t,walk=False)
    c.save(); c.translate(330-40,1565-470); c.rotate(-2.4+math.sin(t*5)*0.18)
    c.set_source_rgba(*INK,1); c.rectangle(-10,0,20,120); c.fill(); circ(c,0,-6,16,INK); c.restore()
    c.restore()

def s3(c,t,d):
    cam(c,t,d,1.0,1.07,px=-20)
    vgrad(c,[(0,(0.02,0.03,0.09)),(0.55,(0.05,0.08,0.18)),(1,(0.08,0.12,0.24))],0,1300)
    random.seed(3)
    for i in range(70):
        sx,sy=random.random()*W,random.random()*1000
        circ(c,sx,sy,1.2+random.random()*2.2,(0.9,0.93,1.0),0.35+0.5*abs(math.sin(t*2+i)))
    glow(c,800,330,300,(0.85,0.90,1.0),0.75); circ(c,800,330,95,(0.96,0.97,1.0))
    circ(c,768,300,20,(0.85,0.88,0.95),0.5); circ(c,830,350,14,(0.85,0.88,0.95),0.5)
    # sea
    vgrad(c,[(0,(0.06,0.10,0.22)),(1,(0.02,0.04,0.10))],1300,H)
    # moon path shimmer
    for i in range(26):
        yy=1320+i*22; ww=130-i*3+math.sin(t*3+i)*18
        rect(c,800-ww/2+math.sin(t*2.2+i*1.3)*14,yy,ww,7,(0.9,0.9,0.95),0.10+0.05*math.sin(t*3+i))
    # ship
    sx=230+t*14
    c.save(); c.translate(sx,1430); c.scale(1.25,1.25); c.rotate(math.sin(t*1.5)*0.015)
    hull=(0.04,0.05,0.10)
    poly(c,[(-290,-60),(300,-60),(240,30),(-250,30)],hull)
    rect(c,-270,-70,560,12,(0.95,0.78,0.42),0.9)
    rect(c,-190,-150,380,90,hull)
    for i in range(6): rect(c,-160+i*62,-128,20,26,(1.0,0.82,0.45),0.85)
    rect(c,-90,-260,46,116,hull); rect(c,40,-240,46,96,hull)
    for k in range(7):
        pr=18+k*11+(t*26%11); circ(c,-66-k*34-(t*40%34),-285-k*42,pr,(0.75,0.78,0.85),0.30-k*0.035)
    c.restore()
    for i in range(3):
        yy=1760+i*60; c.set_source_rgba(0.04,0.06,0.13,0.8); c.move_to(0,H)
        for xx in range(0,W+30,30): c.line_to(xx,yy+math.sin(xx/110+t*2.4+i)*14)
        c.line_to(W,H); c.close_path(); c.fill()

def s4(c,t,d):
    cam(c,t,d,1.0,1.07,px=25)
    vgrad(c,[(0,(0.55,0.28,0.30)),(0.5,(0.92,0.58,0.36)),(0.85,(1.0,0.82,0.55))],0,1350)
    glow(c,330,1080,520,(1.0,0.85,0.55),0.8)
    # hazy skyline layers
    for depth,(yy,aa) in enumerate([(1060,0.28),(1140,0.5)]):
        col=(0.25,0.13,0.18)
        random.seed(depth)
        x=-40
        while x<W:
            bw=random.randint(90,190); bh=random.randint(130,330)-depth*40
            rect(c,x,yy-bh,bw,bh,col,aa)
            x+=bw+random.randint(10,40)
    # crane
    c.set_source_rgba(0.09,0.05,0.10,0.9); c.set_line_width(14)
    c.move_to(880,1250); c.line_to(880,760); c.line_to(600,860); c.stroke()
    c.set_line_width(5); c.move_to(600,860); c.line_to(600,1000); c.stroke()
    # dock
    poly(c,[(0,1250),(1080,1250),(1080,1920),(0,1920)],(0.19,0.11,0.14))
    for px_ in range(40,W,130): rect(c,px_,1250,16,40,(0.07,0.04,0.08))
    # crowd silhouettes
    random.seed(9)
    for i in range(7):
        cx=90+i*150+random.random()*40
        if 420<cx<660: continue
        hs=0.55+random.random()*0.2
        walker(c,cx,1540+random.random()*30,hs,t+i,walk=False,case=random.random()>0.5,hat=True,a=0.92)
    glow(c,540,1300,280,(1.0,0.82,0.50),0.4)
    walker(c,540,1600,1.1,t,walk=False)
    birds(c,t,4,260)

def s5(c,t,d):
    vgrad(c,[(0,(0.10,0.08,0.20)),(0.6,(0.26,0.14,0.26)),(1,(0.45,0.22,0.24))],0,H)
    glow(c,540,700,760,(1.0,0.72,0.38),0.14)
    # ground
    poly(c,[(0,1560),(1080,1520),(1080,1920),(0,1920)],(0.14,0.09,0.16))
    # tree silhouette
    tr=(0.05,0.03,0.08)
    c.set_source_rgb(*tr); c.set_line_width(46)
    c.move_to(540,1560); c.curve_to(520,1300,560,1200,540,1050); c.stroke()
    for ang,ln in [(-0.9,260),(0.8,240),(-0.4,300),(0.45,290),(0.05,200)]:
        c.set_line_width(20); c.move_to(540,1120)
        c.line_to(540+math.sin(ang)*ln,1120-math.cos(ang)*ln*0.9); c.stroke()
    for bx,by,br in [(540,860,190),(330,960,150),(760,950,150),(430,780,120),(660,790,120)]:
        circ(c,bx,by,br,tr)
    # fireflies = family lights, appear over time
    random.seed(5)
    k=ease(t/(d-0.6))
    for i in range(22):
        if i/22>k: break
        fx=250+random.random()*580; fy=680+random.random()*420
        fl=0.5+0.5*math.sin(t*3+i*2)
        glow(c,fx,fy,26,(1.0,0.85,0.45),0.5*fl); circ(c,fx,fy,4,(1.0,0.92,0.65),0.95)
    # couple under tree
    walker(c,430,1560,0.8,t,walk=False,case=False)
    c.set_source_rgba(*tr,1)
    poly(c,[(600,1560),(608,1300),(660,1300),(676,1560)],tr); circ(c,636,1262,38,tr)

def s6(c,t,d):
    cam(c,t,d,1.05,1.0)
    vgrad(c,[(0,(0.05,0.06,0.16)),(0.6,(0.12,0.10,0.26)),(1,(0.30,0.16,0.30))],0,H)
    random.seed(6)
    for i in range(40): circ(c,random.random()*W,random.random()*700,1.5,(0.9,0.9,1),0.3+0.4*abs(math.sin(t+i)))
    # city skyline with lit windows
    random.seed(16); x=-30
    while x<W:
        bw=random.randint(110,210); bh=random.randint(300,700)
        rect(c,x,1500-bh,bw,bh,(0.05,0.05,0.12))
        for r in range(int(bh/90)):
            for q in range(int(bw/60)):
                if random.random()<0.4: rect(c,x+14+q*56,1500-bh+24+r*86,22,30,(1.0,0.80,0.42),0.75)
        x+=bw+random.randint(14,44)
    poly(c,[(0,1500),(1080,1500),(1080,1920),(0,1920)],(0.03,0.03,0.08))
    # balcony woman silhouette with phone glow
    rect(c,0,1640,W,20,(0.08,0.07,0.14))
    for bx in range(30,W,90): rect(c,bx,1500,10,150,(0.08,0.07,0.14))
    glow(c,800,1420,260,(1.0,0.75,0.40),0.5)
    sil=(0.04,0.04,0.09)
    poly(c,[(760,1640),(768,1330),(830,1330),(844,1640)],sil)
    circ(c,800,1288,40,sil)
    c.set_source_rgb(*sil); c.set_line_width(10); c.arc(800,1278,52,math.pi*0.9,math.pi*2.1); c.stroke()
    glow(c,744,1400,70,(0.75,0.85,1.0),0.5); rrect(c,730,1380,30,52,6,(0.75,0.85,1.0),0.9)

def s7(c,t,d):
    vgrad(c,[(0,(0.05,0.05,0.13)),(1,(0.12,0.09,0.22))],0,H)
    # rotating god rays
    c.save(); c.translate(540,820)
    for i in range(10):
        a0=t*0.25+i*math.pi/5
        poly(c,[(0,0),(math.cos(a0)*1400,math.sin(a0)*1400),(math.cos(a0+0.16)*1400,math.sin(a0+0.16)*1400)],(1.0,0.82,0.45),0.05)
    c.restore()
    glow(c,540,820,540,(0.95,0.78,0.42),0.35)
    k=ease(t/0.9); s=0.75+0.3*k
    c.save(); c.translate(540,820); c.scale(s,s); c.rotate(math.sin(t*0.8)*0.02)
    rrect(c,-185,-260,370,520,26,(0.48,0.08,0.14))
    rrect(c,-185,-260,370,520,26,(1,1,1),0.06)
    vgrad(c,[(0,(1,1,1)),(1,(1,1,1))],0,0)  # noop keep context sane
    c.set_source_rgba(*GOLD,1); c.set_line_width(6); c.arc(0,-30,74,0,2*math.pi); c.stroke()
    for i in range(5):
        aa=i*2*math.pi/5-math.pi/2; circ(c,math.cos(aa)*38,-30+math.sin(aa)*38,8,GOLD)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    for txt,yy,sz in [("REPUBBLICA ITALIANA",-182,30),("PASSAPORTO",150,42)]:
        c.set_font_size(sz); w=c.text_extents(txt)[4]; c.set_source_rgb(*GOLD); c.move_to(-w/2,yy); c.show_text(txt)
    c.restore()
    random.seed(7)
    for i in range(30):
        px_=random.random()*W; py_=(random.random()*H+t*35)%H
        circ(c,px_,H-py_,2.5+random.random()*3,GOLD,0.4+0.4*math.sin(t*2+i))

LOGO=cairo.ImageSurface.create_from_png("/home/claude/zittano-web/logo-zittano.png")
def s8(c,t,d):
    vgrad(c,[(0,CREMA),(1,(0.95,0.90,0.80))],0,H)
    a=ease(t/0.5)
    glow(c,540,760,500,(0.95,0.78,0.42),0.25*a)
    c.save(); sc=560/LOGO.get_width(); c.translate((W-560)/2,560); c.scale(sc,sc)
    c.set_source_surface(LOGO,0,0); c.paint_with_alpha(a); c.restore()
    for txt,yy,sz,col,it in [("Si es ciudadanía italiana,",1110,60,(0.12,0.10,0.14),0),("es Zittano.",1195,74,(0.72,0.55,0.22),1)]:
        c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(sz); w=c.text_extents(txt)[4]; c.set_source_rgba(*col,a); c.move_to((W-w)/2,yy); c.show_text(txt)
    b=ease((t-0.5)/0.5)
    rrect(c,190,1300,700,118,59,(0.145,0.72,0.37),b)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    txt="WhatsApp 11 7367-4060"; w=c.text_extents(txt)[4]; c.set_source_rgba(1,1,1,b); c.move_to((W-w)/2,1374); c.show_text(txt)
    c.set_font_size(32); txt="Desde 2014 · +16.700 carpetas presentadas"; w=c.text_extents(txt)[4]
    c.set_source_rgba(0.25,0.22,0.22,b); c.move_to((W-w)/2,1480); c.show_text(txt)
    for i,col in enumerate([(0,0.57,0.27),(1,1,1),(0.81,0.17,0.22)]): rect(c,i*W/3,0,W/3,14,col)

SC={"s1":s1,"s2":s2,"s3":s3,"s4":s4,"s5":s5,"s6":s6,"s7":s7,"s8":s8}
CAPS={
 "s1":"Querida nieta:|en 1900 dejé *mi pueblo*",
 "s2":"Le prometí a mi mamá:|*\"vuelvo pronto\"*",
 "s3":"Fueron casi *30 días*|mirando el mar",
 "s4":"En *Buenos Aires*|conocí a tu nonna",
 "s5":"Nunca volví.|Pero mi Italia *sigue en vos*",
 "s6":"En tu apellido.|En tu *derecho*",
 "s7":"Andá a buscarla. *Es tuya.*|Te quiere, tu nonno",
 "s8":"",
}
def render(name,dur,only_frame=None):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    def frame(t):
        c.save(); c.set_source_rgb(0,0,0); c.paint()
        c.save(); SC[name](c,t,dur); c.restore()
        if CAPS[name]: caption(c,CAPS[name],t-0.25)
        if name=="s1":
            a=ease((t-0.1)/0.4)
            c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
            txt="LA CARTA DEL NONNO · 1900"; w=c.text_extents(txt)[4]
            c.set_source_rgba(*GOLD,a*0.95); c.move_to((W-w)/2,170); c.show_text(txt)
            rect(c,(W-120)/2,195,120,4,GOLD,a*0.9)
        c.restore()
    if only_frame is not None:
        frame(only_frame); surf.write_to_png(f"{OUT}/{name}_{only_frame:.1f}.png"); return
    n=int(round(dur*FPS)); tmp=f"{OUT}/{name}.tmp.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-vf","fade=in:0:10","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
    for f in range(n):
        frame(f/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    assert p.wait()==0; os.replace(tmp,f"{OUT}/{name}.mp4")

if __name__=="__main__":
    if sys.argv[1]=="stills":
        for n,t in [("s1",2.4),("s2",2.0),("s3",2.6),("s4",2.0),("s5",3.5),("s6",2.0),("s7",2.2),("s8",2.6)]:
            render(n,5.0,only_frame=t)
    else:
        durs=dict(x.split("=") for x in sys.argv[2].split(","))
        for n,d in durs.items(): render(n,float(d))
