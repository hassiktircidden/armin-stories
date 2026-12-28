"""Drawing helpers shared by the episodes: ball, wood, label, panel, coloured text, headline, tag, time bar, tile."""
import math,cairocffi as cairo,bg,base as B
from rig import *
from bg import T
def ball(c,x,y,r):
    ell(c,x,y,r,r,'#ffffff');c.new_path();c.arc(x,y,r,0,2*PI);col(c,'#1d2b45');c.set_line_width(r*.07);c.stroke()
    poly(c,[(x+math.sin(a*2*PI/5)*r*.38,y-math.cos(a*2*PI/5)*r*.38) for a in range(5)],'#1d2b45')
    for a in range(5): an=a*2*PI/5;line(c,[(x+math.sin(an)*r*.38,y-math.cos(an)*r*.38),(x+math.sin(an)*r*.8,y-math.cos(an)*r*.8)],'#1d2b45',r*.08)
def wood(c,h='#c99b6d'):
    c.set_source_rgb(*rgb(h));c.paint()
    for i in range(12): rr(c,0,i*92,1920,3,0,shade(h,.9),.8)
def label(c,s,x,y,z=64,g=1,fc='#d9541e'):
    if g<=0: return
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=c.text_extents(s)[4]+70;c.save();c.translate(x,y);c.scale(g,g);rr(c,-w/2,-z*.85+6,w,z*1.5,z*.4,'#1c2340',.18);rr(c,-w/2,-z*.85,w,z*1.5,z*.4,'#fffdf7');T(c,s,0,z*.25,z,fc);c.restore()
def panel(c,x,y,w,h,f='#fffdf7'): rr(c,x,y+10,w,h,44,'#1c2340',.16);rr(c,x,y,w,h,44,f)
def rich(c,s,x,y,z,al=1,center=True):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);sp=z*.28;ws=s.split();wd=[c.text_extents(w)[4] for w in ws];xx=x-((sum(wd)+sp*(len(ws)-1))/2 if center else 0)
    for w,d in zip(ws,wd): T(c,w,xx,y,z,B.color(w),'l',al);xx+=d+sp
def head(c,s,cl='#1d2b45'): rr(c,410,44,1100,104,52,cl);T(c,s,960,116,56,'#ffd84d')
def tag(c,s,x,y,bgc,fc='#ffffff',w=420): rr(c,x-w/2,y-52,w,76,38,bgc);T(c,s,x,y+3,42,fc)
def bar(c,x,y,w,u): rr(c,x,y,w,30,15,'#d8e6e4');rr(c,x,y,max(30,w*(1-u)),30,15,'#2f9e63')
def tile(c,s,x,y,w,cl,z=96): rr(c,x-w/2,y-95,w,150,30,cl);T(c,s,x,y+8,z,'#ffffff')
