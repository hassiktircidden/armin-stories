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
