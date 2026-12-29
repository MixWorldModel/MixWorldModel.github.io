"""Render an original conceptual animation of synchronized grasp and release."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, subprocess

folder=Path(__file__).parent/'media'
S=2
font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',44,index=1)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

def frame(t):
    im=Image.new('RGBA',(2240,800))
    d=ImageDraw.Draw(im)
    def xy(*p): return tuple(round(i*S) for i in p)
    def line(points,c,w=2):
        d.line([xy(*p) for p in points],c,w*S,joint='curve')
    def dot(x,y,r,c):
        d.ellipse(xy(x-r,y-r,x+r,y+r),c)
    def box(x,y,w,h,r,c):
        d.rounded_rectangle(xy(x,y,x+w,y+h),r*S,c)
    def label(x,y,s,c):
        d.text(xy(x,y),s,font=font,fill=c,anchor='mm')
    def mix(a,b,f):
        return tuple(round(i+(j-i)*f) for i,j in zip(a,b))
    merge=ease((t-2.3)/1.25)-ease((t-6.7)/1.35)
    reset=ease((t-7.45)/1.35)
    abstract=ease((t-2.95)/.65)-ease((t-8.35)/.6)
    bg=(255,255,255)
    teal=(0,119,107)
    for side,base,title in [(-1,(45,100,188),'Real world'),(1,(32,136,75),'Simulation')]:
        center=560+side*277*(1-merge)
        color=mix(base,teal,abstract)
        label(560+side*277,41,title,(*base,round(255*(1-merge))))
        line([(center-221,328),(center+221,328)],color,2)
        # Each domain has a distinct surface texture.
        for k in range(14):
            a=center-209+k*31
            line([(a,337),(a+side*10,346)],(*base,round(100*(1-abstract))))
        x=center-80+160*ease((t-3.2)/2.4)
        by=302-48*ease((t-1.35)/.85)+48*ease((t-5.65)/.65)
        gy=by-117*(1-ease((t-.1)/.85)+ease((t-6.7)/.82))
        gap=14*(1-ease((t-.95)/.35)+ease((t-6.31)/.35))
        box(center+41,324,78,6,3,'#f9c584')
        for edge in [41,119]:
            line([(center+edge,316),(center+edge,327)],'#f9c584',2)
        dt=max(0,t-4.4)
        travel=129*(1-max(0,1-dt/1.9)**2)
        ball=center+26+math.sqrt(28**2-20**2)+travel
        dot(ball,300,28,'#af99ff')
        a=travel/28
        dot(ball+16*math.sin(a),300-16*math.cos(a),5,'#6651aa')
        if 0<dt<.4:
            for angle in [-1.4,-1,-.6]:
                r=12+dt*58
                line([(center+26+q*math.cos(angle),280+q*math.sin(angle)) for q in (r,r+10)],
                     (232,119,22,round(255*(1-dt/.4))),3)
        # Two-link inverse kinematics keeps the robot base stationary.
        bx=center-166
        dx,dy=x-bx,gy-53-306
        dist=math.hypot(dx,dy)
        h=math.sqrt(174**2-dist**2/4)
        elbow=(bx+dx/2+dy*h/dist,306+dy/2-dx*h/dist)
        joints=[(bx,306),elbow,(x,gy-53)]
        width=round(26-17*abstract)
        for a,b in zip(joints,joints[1:]):
            line([a,b],color,width)
            line([a,b],mix(color,bg,.22),max(1,width//3))
        for a,b in joints:
            dot(a,b,width*.72,color)
            dot(a,b,width*.42,bg)
            dot(a,b,3,color)
        box(bx-34,314,68,14,4,color)
        box(x-30,gy-48,60,12,4,color)
        for sign in [-1,1]:
            xx=x+sign*(29+gap)
            line([(x+sign*22,gy-42),(xx,gy-29),(xx,gy+5)],color,7)
        orange=(255,161,74)
        if side<0:
            # Continuous diagonal lighting fades as the two representations merge.
            n=52*S
            mask=Image.new('L',(n,n))
            ImageDraw.Draw(mask).rounded_rectangle((0,0,n-1,n-1),radius=4*S,fill=255)
            ramp=Image.linear_gradient('L').resize((n,n))
            ramp=Image.blend(ramp,ramp.transpose(Image.Transpose.ROTATE_270),.32)
            from PIL import ImageOps
            surface=ImageOps.colorize(ramp,(255,218,152),(192,77,12),mid=orange)
            im.paste(Image.blend(surface,Image.new('RGB',surface.size,orange),abstract),
                     xy(x-26,by-26),mask)
        else:
            box(x-26,by-26,52,52,4,orange)
    label(560,41,'Shared dynamics',(*teal,round(255*merge)))
    for i,(start,name) in enumerate([(0,'Grasp'),(1.35,'Lift'),(4.3,'Collision'),(5.65,'Place')]):
        active=start<=t<[1.35,4.3,5.65,8.2][i]
        label(350+140*i,373,name,teal if active else '#687781')
    return im

if __name__=='__main__':
    def frames():
        for n in range(180):
            im=frame(n/20)
            if n>164:
                im=Image.blend(im.convert('RGBa'),frame(0).convert('RGBa'),
                               ease((n-164)/16)).convert('RGBA')
            yield im.resize((1344,480))
    seq=frames()
    next(seq).save(folder/'shared-loop.webp',save_all=True,append_images=seq,
                   duration=50,loop=0,lossless=True,method=2)
    frame(4.53).resize((1120,400)).save(folder/'shared.webp')
