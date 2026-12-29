"""Parts that are the same on every cover of the series (drawing size 1920x1080). Use both in thumb.py."""
from rig import rr
from bg import T
def badge(c,level='A1'):
    rr(c,60,36,800,120,40,'#1d2b45');rr(c,60,36,210,120,40,'#d6293a');T(c,level,165,126,86,'#ffffff');T(c,'SLOW ENGLISH',560,122,70,'#ffd84d')
def topicbox(c,n,topic,grammar=''):
    """n: lesson number; topic: one or two words; grammar: the pattern, may be empty."""
    def fit(s,z,w):
        c.select_font_face('Poppins',0,1);c.set_font_size(z);e=c.text_extents(s)[4];return z if e<=w else z*w/e
    rr(c,60,722,370,130,34,'#ffd84d');T(c,'LESSON %d'%n,245,788,62,'#1d2b45')
    rr(c,60,806,640,226,40,'#1d2b45');T(c,topic,380,900 if grammar else 948,fit(topic,86,570),'#ffffff')
    if grammar: T(c,grammar,380,990,fit(grammar,66,570),'#ffd84d')

def lesson(c,n,topic,lines,hook,top,bottom,people):
    """Cover since 29 December 2026: it must look like an English lesson for teenagers and adults, not like a children's cartoon.
    lines: two lists of (text,colour), the grammar pattern, the biggest thing on the cover. hook: the story sentence in the speech bubble, one or two lines. people(c): draws the right side (x over 1080)."""
    import bg
    bg.grad(c,0,0,1920,1080,top,bottom);people(c)
    rr(c,0,0,1920,170,0,'#101a2e');rr(c,50,30,190,112,26,'#d6293a');T(c,'A1',145,115,84,'#ffffff')
    c.select_font_face('Poppins',0,1);c.set_font_size(84);c.move_to(285,115);c.set_source_rgb(1,1,1);c.show_text('SLOW ENGLISH  |  LESSON %d'%n)
    def width(L,z): c.set_font_size(z);return sum(c.text_extents(t)[4] for t,_ in L)
    z=min(250,*(250*960/width(L,250) for L in lines))
    for L,y in zip(lines,(455,735)):
        x=60;c.set_font_size(z)
        for t,h in L:
            c.move_to(x,y);c.text_path(t);c.set_line_join(1);c.set_source_rgb(.06,.10,.18);c.set_line_width(30);c.stroke_preserve();r=[int(h[i:i+2],16)/255 for i in(1,3,5)];c.set_source_rgb(*r);c.fill();x+=c.text_extents(t)[4]
    c.set_font_size(92);w=c.text_extents(topic)[4];k=min(1,800/w);rr(c,60,860,w*k+110,150,36,'#ffd84d');T(c,topic,60+(w*k+110)/2,968,92*k,'#101a2e')
def bubble(c,lines,x,y,tx,ty,z=62):
    """speech bubble with its middle at x,y and its point at tx,ty"""
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=max(c.text_extents(t)[4] for t in lines)+80;h=len(lines)*z*1.2+50
    c.move_to(x-45,y+h/2-8);c.line_to(tx,ty);c.line_to(x+45,y+h/2-8);c.close_path();c.set_source_rgb(1,1,1);c.fill()
    rr(c,x-w/2,y-h/2,w,h,40,'#ffffff')
    for i,t in enumerate(lines): T(c,t,x,y-h/2+25+z*(1.0+1.2*i),z,'#101a2e')

def story(c,n,topic,grammar,hook,top,bottom,people):
    """Cover since 30 December 2026: the story problem is the biggest thing, the lesson is a small box. hook: two lines, 2 to 5 words together. people(c): right side, one or two big faces with a clear feeling."""
    import bg
    bg.grad(c,0,0,1920,1080,top,bottom);people(c);badge(c)
    c.select_font_face('Poppins',0,1)
    def width(t,z): c.set_font_size(z);return c.text_extents(t)[4]
    y=[430,690]
    for t,yy,h in zip(hook,y,('#ffffff','#ffd84d')):
        z=min(270,250*980/width(t,250));c.set_font_size(z);c.move_to(55,yy);c.text_path(t);c.set_line_join(1);c.set_source_rgb(.05,.08,.15);c.set_line_width(34);c.stroke_preserve();r=[int(h[i:i+2],16)/255 for i in(1,3,5)];c.set_source_rgb(*r);c.fill()
    a='LESSON %d'%n;b=topic+(':  '+grammar if grammar else '');wa=width(a,54)+70;wb=width(b,54)+80
    rr(c,60,880,wa+wb,120,30,'#101a2e');rr(c,60,880,wa,120,30,'#ffd84d');T(c,a,60+wa/2,960,54,'#101a2e');T(c,b,60+wa+wb/2,960,54,'#ffffff')
