import sys, os, math, subprocess, random
sys.path.insert(0,"/home/claude/scripts")
import cairocffi as cairo
import cine, cool
from cine import ease, vgrad, rect, circ, GOLD, CREMA, SERIF, SANS
from cool import punch, shake, flag_wipe, echo_text, sticker, Confetti, word_pop
W,H,FPS=1080,1920,30
NOCHE=(0.05,0.05,0.12)
OUT="/home/claude/diarias"; os.makedirs(OUT,exist_ok=True)
APE="LOMBARDI"
random.seed(5)
DUST=[(random.uniform(0,W),random.uniform(0,H),random.uniform(1.2,3.4),random.uniform(0.25,0.8),random.uniform(12,40)) for _ in range(80)]
BOOT=[(0.14,0.14),(0.22,0.08),(0.34,0.05),(0.46,0.07),(0.56,0.05),(0.66,0.08),(0.60,0.16),(0.58,0.24),(0.62,0.32),(0.68,0.40),(0.72,0.46),(0.78,0.44),(0.82,0.47),(0.77,0.52),(0.86,0.56),(0.92,0.62),(0.86,0.66),(0.80,0.62),(0.74,0.66),(0.72,0.74),(0.70,0.82),(0.72,0.90),(0.66,0.94),(0.60,0.90),(0.62,0.82),(0.58,0.74),(0.52,0.66),(0.46,0.58),(0.40,0.50),(0.34,0.42),(0.30,0.34),(0.24,0.28),(0.16,0.24),(0.10,0.20)]
SICILIA=[(0.44,0.96),(0.56,0.94),(0.62,0.99),(0.54,1.04),(0.44,1.02),(0.40,0.99)]
CERDENA=[(0.10,0.46),(0.16,0.44),(0.18,0.52),(0.17,0.62),(0.11,0.64),(0.08,0.55)]
PIN=(0.49,0.52)

def poly_path(c,pts,X,Y,S):
    c.new_path()
    for i,(px,py) in enumerate(pts):
        c.line_to(X+px*S,Y+py*S) if i else c.move_to(X+px*S,Y+py*S)
    c.close_path()

DUR=16.0; N=int(DUR*FPS)
conf=Confetti(seed=7)
LOGO=cairo.ImageSurface.create_from_png("/home/claude/logo_dark.png")
LW_,LH_=LOGO.get_width(),LOGO.get_height()
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-vf","vignette=PI/4.5,noise=alls=4:allf=t+u","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f"{OUT}/apellido_lombardi_raw.mp4"],stdin=subprocess.PIPE)

# beats: 0 intro titulo | 1.1 wipe | 1.5 SLAM apellido | 3.2 mapa+camara a calabria | 6.0 ruta barco | 8.0 stickers datos | 10.4 pregunta | 11.8 wipe | 12.2 CTA
for f in range(N):
    t=f/FPS
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    # ===== camara =====
    z=1.0+0.05*(t/DUR)
    z+=punch(t,1.5)+punch(t,3.3,0.1)+punch(t,12.2,0.12)
    # push-in a calabria entre 4.6 y 7.6
    kcal=ease((t-4.6)/0.9)-ease((t-7.4)/0.7)
    cxf,cyf=W/2,H/2
    if kcal>0:
        z+=0.28*kcal
        cxf=W/2+(563-W/2)*kcal*0.8
        cyf=H/2+(853-H/2)*kcal*0.8
    sx,sy=shake(t,1.5); sx2,sy2=shake(t,12.2,10)
    c.save()
    c.translate(W/2+sx+sx2,H/2+sy+sy2)
    c.scale(z,z); c.translate(-cxf,-cyf)
    # fondo
    vgrad(c,[(0,NOCHE),(0.5,(0.10,0.12,0.23)),(1,(0.04,0.045,0.10))])
    cine.glow(c,W/2,760,860,(0.9,0.72,0.4),0.11)
    # ghost
    c.save(); c.translate(W/2,1080); c.rotate(-0.14)
    c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC,cairo.FONT_WEIGHT_BOLD); c.set_font_size(300)
    w=c.text_extents(APE)[4]; c.set_source_rgba(*CREMA,0.05); c.move_to(-w/2,0); c.show_text(APE)
    c.restore()
    for x0,y0,r,a0,sp in DUST:
        y=(y0-sp*t)%H; x=x0+math.sin(t*0.7+y0)*16
        circ(c,x,y,r,GOLD,a0*0.32)
    # apertura con barras saliendo (movimiento desde el frame 1)
    flag_wipe(c,t,-0.32,0.5)
    # ===== beat 0: titulo gigante =====
    if t<1.75:
        a=min(1,ease(t/0.25))
        fade=1-ease((t-1.3)/0.3)
        aa=a*fade
        word_pop(c,["EL","APELLIDO"],700,120,t,0.05,col=CREMA)
        word_pop(c,["DEL","DÍA"],870,120,t,0.35,col=CREMA,hot_idx=1)
        if t>0.75:
            k=ease((t-0.75)/0.3)
            rect(c,(W-480*k)/2,940,480*k,6,GOLD,0.95*fade)
    # ===== beat: apellido slam =====
    if t>1.55:
        aA=1.0
        if t>11.8: aA=1-ease((t-11.8)/0.3)
        yA=330
        sA=1.0
        c.save(); c.translate(W/2,yA); c.scale(sA,sA); c.translate(-W/2,-yA)
        echo_text(c,APE,yA+45,150,CREMA,ease((t-1.55)/0.2)*aA)
        ksh=((t-2.0)*0.55)%1.6
        if 0<ksh<1 and aA>0.5:
            shx=-200+(W+400)*ksh
            c.save(); c.rectangle(40,yA-120,W-80,210); c.clip()
            gsh=cairo.LinearGradient(shx-110,0,shx+110,0)
            gsh.add_color_stop_rgba(0,1,1,1,0); gsh.add_color_stop_rgba(0.5,1,0.97,0.85,0.28); gsh.add_color_stop_rgba(1,1,1,1,0)
            c.set_source(gsh); c.rectangle(40,yA-120,W-80,210); c.fill(); c.restore()
        c.restore()
        ul=ease((t-1.95)/0.4)
        if ul>0:
            for i,col in enumerate([cool.VERDEIT,cool.BLANCO,cool.ROJO]):
                rect(c,W/2-330+i*220,420,220*ul,7,col,0.95*aA)
    for tf0 in (1.55,12.3):
        ftt=t-tf0
        if 0<=ftt<0.12: rect(c,0,0,W,H,(1,0.98,0.92),0.55*(1-ftt/0.12))
    # ===== mapa =====
    am=ease((t-2.6)/0.6)
    if am>0 and t<11.9:
        aM=am*(1-ease((t-11.5)/0.4))
        s=1.0+0.35*(1-ease((t-2.6)/0.5))
        c.save(); c.translate(560,1050); c.rotate(-0.06); c.scale(s,s); c.translate(-560,-1050)
        MX,MY,MS=240,510,660
        for pts in (BOOT,SICILIA,CERDENA):
            poly_path(c,pts,MX,MY,MS)
            gmap=cairo.LinearGradient(MX,MY,MX,MY+MS)
            gmap.add_color_stop_rgba(0,0.22,0.26,0.44,aM); gmap.add_color_stop_rgba(1,0.13,0.16,0.30,aM)
            c.set_source(gmap); c.fill_preserve()
            c.set_source_rgba(*CREMA,0.2*aM); c.set_line_width(10); c.stroke_preserve()
            c.set_source_rgba(*GOLD,0.9*aM); c.set_line_width(3.2); c.stroke()
        px,py=MX+PIN[0]*MS,MY+PIN[1]*MS
        ac=ease((t-3.6)/0.6)
        if ac>0: cine.glow(c,px,py,170,(0.95,0.78,0.42),(0.45+0.2*math.sin(t*3.0))*ac*aM)
        apn=ease((t-4.0)/0.4)
        if apn>0:
            drop=(1-apn)*(-160)
            c.set_source_rgba(0.85,0.18,0.23,apn*aM)
            c.arc(px,py-26+drop,16,0,2*math.pi); c.fill()
            c.new_path(); c.move_to(px-14,py-20+drop); c.line_to(px,py+6+drop); c.line_to(px+14,py-20+drop); c.close_path(); c.fill()
            c.set_source_rgba(1,1,1,apn*aM); c.arc(px,py-26+drop,6,0,2*math.pi); c.fill()
            k=(t*1.3)%1
            c.set_source_rgba(0.85,0.18,0.23,apn*aM*(1-k)*0.7); c.set_line_width(3.5)
            c.arc(px,py-20,18+46*k,0,2*math.pi); c.stroke()
        # etiqueta gioiosa al lado del pin
        ag=ease((t-4.9)/0.4)
        if ag>0:
            c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
            tg="TOCCO CAUDIO"; wg=c.text_extents(tg)[4]
            c.set_source_rgba(0,0,0,0.6*ag*aM); c.rectangle(px+30,py-58,wg+28,52); c.fill()
            c.set_source_rgba(*GOLD,ag*aM); c.move_to(px+44,py-22); c.show_text(tg)
        # ruta
        tr=ease((t-6.0)/1.5)
        if tr>0:
            x1,y1=170,1560
            cxp,cyp=(px+x1)/2-240,(py+y1)/2-80
            segs=64; pts2=[]
            for i in range(segs+1):
                u=i/segs
                bx=(1-u)**2*px+2*(1-u)*u*cxp+u*u*x1
                by=(1-u)**2*py+2*(1-u)*u*cyp+u*u*y1
                pts2.append((bx,by))
            n=int(segs*tr)
            # estela glow
            c.set_source_rgba(0.98,0.85,0.5,0.25*aM); c.set_line_width(12)
            c.new_path(); c.move_to(*pts2[0])
            for q in pts2[1:n+1]: c.line_to(*q)
            c.stroke()
            c.set_source_rgba(1,0.88,0.55,aM); c.set_line_width(6.5)
            c.set_dash([4,20],-(t*90)%24)
            c.new_path(); c.move_to(*pts2[0])
            for q in pts2[1:n+1]: c.line_to(*q)
            c.stroke(); c.set_dash([])
            if 1<n and tr<1:
                bx,by=pts2[n]; qx,qy=pts2[n-1]
                ang=math.atan2(by-qy,bx-qx)
                c.save(); c.translate(bx,by); c.rotate(ang)
                c.set_source_rgba(*CREMA,aM)
                c.new_path(); c.move_to(18,0); c.line_to(-12,-11); c.line_to(-12,11); c.close_path(); c.fill()
                cine.glow(c,0,0,40,(0.98,0.85,0.5),0.5*aM)
                c.restore()
        c.restore()
    c.restore()
    # ===== stickers (fuera de camara para que queden firmes) =====
    if t<11.9:
        af=1-ease((t-11.5)/0.4)
        if af>0:
            if t>7.6: sticker(c,"BUENOS AIRES 🇦🇷".replace(" 🇦🇷",""),250,1640,-0.06,t,7.6)
            sticker(c,"CAMPANIA · MOLISE",W/2+140,1360,0.05,t,8.2)
            sticker(c,"SIGNIFICA: DE LOMBARDÍA",W/2-60,1480,-0.04,t,8.6,hot=False)
    if 10.4<t<12.0:
        word_pop(c,["Un","Lombardi","en","tu","árbol?"],1800,62,t,10.4,gap=0.1,hot_idx=1)
    # ===== wipe bandera =====
    flag_wipe(c,t,11.9,0.5)
    # ===== CTA =====
    if t>12.35:
        a=ease((t-12.35)/0.4)
        rect(c,0,0,W,H,(0.03,0.035,0.09),1)
        vgrad(c,[(0,NOCHE),(0.5,(0.09,0.11,0.21)),(1,(0.04,0.045,0.10))])
        c.save(); c.translate(W/2,760); c.rotate(-0.12)
        c.select_font_face(SERIF,cairo.FONT_SLANT_ITALIC,cairo.FONT_WEIGHT_BOLD); c.set_font_size(250)
        w=c.text_extents(APE)[4]; c.set_source_rgba(*CREMA,0.05); c.move_to(-w/2,0); c.show_text(APE)
        c.restore()
        conf.draw(c,t,12.35,a*0.9)
        word_pop(c,["Comentá","TU","apellido"],830,86,t,12.5,gap=0.12,hot_idx=1)
        word_pop(c,["y","lo","investigamos"],950,86,t,12.9,gap=0.1,col=GOLD)
        bob=math.sin(t*6)*14
        ab=ease((t-13.4)/0.3)
        if ab>0:
            c.set_source_rgba(*GOLD,ab)
            c.new_path(); c.move_to(W/2-12,1030+bob); c.line_to(W/2+12,1030+bob); c.line_to(W/2+12,1092+bob); c.line_to(W/2+34,1092+bob); c.line_to(W/2,1136+bob); c.line_to(W/2-34,1092+bob); c.line_to(W/2-12,1092+bob); c.close_path(); c.fill()
        if t>13.7:
            a2=ease((t-13.7)/0.4)
            tgt=520.0; sc=tgt/LW_
            c.save(); c.translate((W-tgt)/2,1210+(1-a2)*24); c.scale(sc,sc)
            c.set_source_surface(LOGO,0,0); c.get_source().set_filter(cairo.FILTER_BEST)
            c.paint_with_alpha(a2); c.restore()
            c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(36); tw2="zittano.com.ar"; w2=c.text_extents(tw2)[4]
            c.set_source_rgba(*CREMA,0.85*a2); c.move_to((W-w2)/2,1570); c.show_text(tw2)
    for i,col in enumerate([cool.VERDEIT,(1,1,1),cool.ROJO]): rect(c,i*W/3,0,W/3,12,col)
    c.select_font_face(SANS,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(28)
    tw="Z I T T A N O"; w=c.text_extents(tw)[4]
    c.set_source_rgba(*CREMA,0.55); c.move_to(W-w-40,70); c.show_text(tw)
    fo=max(0.0,(t-(DUR-0.4))/0.4)
    if fo>0: rect(c,0,0,W,H,(0,0,0),fo)
    p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); p.wait()
print("apellido v3 ok")
