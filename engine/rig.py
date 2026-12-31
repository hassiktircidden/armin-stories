import cairocffi as cairo, math, random, re
PI=math.pi
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def col(c,h,a=1): c.set_source_rgba(*rgb(h),a)
def shade(h,f):
    r=[max(0,min(1,v*f)) for v in rgb(h)]; return '#%02x%02x%02x'%tuple(int(v*255) for v in r)
def ell(c,x,y,rx,ry,h,a=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();col(c,h,a);c.fill()
def rr(c,x,y,w,h,r,fill=None,a=1):
    c.new_path();r=min(r,w/2,h/2)
    c.arc(x+w-r,y+r,r,-PI/2,0);c.arc(x+w-r,y+h-r,r,0,PI/2);c.arc(x+r,y+h-r,r,PI/2,PI);c.arc(x+r,y+r,r,PI,1.5*PI);c.close_path()
    if fill: col(c,fill,a);c.fill()
def poly(c,p,h,a=1):
    c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();col(c,h,a);c.fill()
def line(c,p,h,w,a=1):
    c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];col(c,h,a);c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.stroke()
def curve(c,p,h,w):
    c.new_path();c.move_to(*p[0]);c.curve_to(*p[1],*p[2],*p[3]);col(c,h);c.set_line_width(w);c.set_line_cap(1);c.stroke()

# skin, hair colour, hair style, top colour, top style, legs colour, height scale, extras
K=dict(
 Armin=('#e8b48c','#2b1d18','tousle','#f2b632','hoodie','#34507a',1.0,'badge'),
 Jack=('#f6cfb4','#c8662e','side','#3d6b57','shirt','#3a3a48',1.12,'badge beard'),
 Emma=('#f8d6c0','#a8452a','long','#5b7fc4','sweater','#2f3a55',.97,'badge'),
 Marco=('#e6b48e','#2a201c','side','#c8453c','shirt','#3a3a48',1.03,'badge mous'),
 Hanna=('#f7d3bb','#e6c06a','bob','#4b9aa8','blazer','#2f3a55',.98,'badge glasses'),
 Piotr=('#f4ccb0','#8a6a48','short','#6b5aa8','sweater','#3a3a48',1.06,'badge'),
 Elsa=('#fadcc8','#f0d68c','bun','#e58aa0','sweater','#46506e',1.0,'badge'),
 Sofia=('#e2ad84','#4a2c20','curly','#2f8f6b','blazer','#2f3a55',.96,'badge'),
 Yuki=('#f5d2b2','#1f1a22','bob','#e8686a','sweater','#3b4468',.93,'badge'),
 Wei=('#efc69e','#1f1a22','short','#3f7fb8','hoodie','#30343f',1.02,'badge'),
 Priya=('#b97c52','#1e1615','braid','#e08a2c','dress','#7a3d78',.95,'badge'),
 Minh=('#e9bf94','#221c1e','side','#58a55c','shirt','#3a3f55',.97,'badge glasses'),
 Omar=('#c48a5e','#1d1614','curlys','#e9e2d2','shirt','#5a4a3c',1.06,'badge beard'),
 Ada=('#7a4a30','#1b1312','afro','#f0b429','dress','#a8452a',1.0,'badge'),
 Eleni=('#e9b993','#3a241b','long','#5aa6d6','blazer','#38405c',.97,'badge'),
 Carmen=('#e0a67c','#201715','bun','#d23f4a','dress','#8a2b34',.98,'badge'),
 Ivan=('#f7d5bf','#b9a27a','short','#46566f','sweater','#30343f',1.1,'badge beard'),
 Liam=('#eebc96','#d9a648','tousle','#3fa7a0','tee','#8a7350',1.06,'badge'),
 Ana=('#a86c46','#22160f','curly','#f4d03a','tee','#2e8b57',.98,'badge'),
 Emily=('#f3c9ac','#8a4b2c','pony','#4668b0','tee','#3a4a70',.99,'badge'),
 Diego=('#c98f62','#1f1715','short','#3b8f5a','shirt','#3a3340',1.0,'badge mous'),
 Lucas=('#e6b48e','#4b3222','tousle','#7ec0ea','tee','#33415f',1.05,'badge'),
 Valentina=('#c99068','#f2efec','bun','#8a4f9e','blazer','#4a3560',.96,'glasses old'),
)
_r=random.Random(5)
for i in range(40):
    K[f'x{i}']=(_r.choice(['#f6cfb4','#e2ad84','#c48a5e','#7a4a30','#f5d2b2']),_r.choice(['#2b1d18','#8a4b2c','#d9b25a','#1f1a22','#8b8b90']),_r.choice(['short','side','bob','long','bun','curly','tousle','pony','curlys']),_r.choice(['#7fa8c9','#c98a7f','#8fb996','#c9b37f','#a38fc0','#7f8fa8','#d0a0b0']),_r.choice(['shirt','sweater','blazer','tee']),'#4a5068',_r.uniform(.92,1.08),'badge')

def ik(s,h,l1,l2,bend):
    dx,dy=h[0]-s[0],h[1]-s[1];d=max(1e-3,math.hypot(dx,dy));m=l1+l2-1
    if d>m: h=(s[0]+dx*m/d,s[1]+dy*m/d);d=m
    a=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));b=math.atan2(dy,dx)+bend*a
    return (s[0]+l1*math.cos(b),s[1]+l1*math.sin(b)),h

POSES={ # right-screen hand (hx,hy) and left-screen hand, relative to feet origin
 'rest':((86,-198),(-86,-198)),'hold':((42,-292),(-42,-292)),'open':((158,-338),(-158,-338)),
 'wave':((150,-470),(-86,-198)),'self':((22,-335),(-86,-198)),'point':((165,-360),(-86,-198)),
 'up':((130,-560),(-130,-560)),'clap':((14,-360),(-14,-360)),'eat':((34,-425),(-60,-260)),'desk':((44,-228),(-44,-228)),'phone':((60,-300),(-86,-198)),'shh':((60,-300),(-86,-198)),'show':((95,-400),(-86,-198)),'shy':((22,-262),(-22,-262)),
}
def notebook(c,x,y,s=1,rot=0,open_=False,color='#2f6fc4'):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if open_:
        rr(c,-62,-38,124,78,6,color);rr(c,-57,-36,56,70,3,'#fffaf0');rr(c,1,-36,56,70,3,'#fffaf0')
    else:
        rr(c,-34,-44,68,88,7,color);rr(c,-34,-44,14,88,5,shade(color,.75));rr(c,-10,-24,34,18,3,'#ffffff',.85)
    c.restore()

def person(c,name,x,y,s=1,face=0,pose='rest',mood='happy',talk=0.,t=0.,sit=False,look=0,walk=0,item=None,dance=0,legs=True,nose=False,seed=None,blush=0,tired=0,gloves=0,bandage=0,hop=0):
    sk,hc,hs,tc,ts,lc,ht,ex=K[name];ph=(hash_(name)%100)/100*6.28
    sd=shade(sk,.86);td=shade(tc,.82);m_=re.search(r'sh=(#\w{6})',ex);shc=m_.group(1) if m_ else '#2c2a33'
    def foot(x_,y_,sg_):
        # shoe, sore foot in a sock (uSock) or bandaged foot (uBand)
        if sg_>0 and 'uSock' in ex: rr(c,x_-20,y_-26,40,26,10,'#f7f3ea');rr(c,x_-24,y_-12,64,32,16,'#f7f3ea');ell(c,x_+24,y_+3,16,12,'#e8635a',.75)
        elif sg_>0 and 'uBand' in ex:
            rr(c,x_-23,y_-44,46,46,10,'#ffffff');rr(c,x_-27,y_-14,66,34,16,'#ffffff');[line(c,[(x_-20,y_-34+q*14),(x_+20,y_-28+q*14)],'#c3ced8',3) for q in range(3)];line(c,[(x_+6,y_-10),(x_+22,y_+16)],'#c3ced8',3);line(c,[(x_+22,y_-10),(x_+4,y_+16)],'#c3ced8',3)
        else: rr(c,x_-23+sg_*4,y_-6,48,22,10,shc);(rr(c,x_-23+sg_*4,y_+10,48,6,3,'#ffffff',.6) if m_ else None)
    c.save();c.translate(x,y);c.scale(s*ht,s*ht)
    if legs: ell(c,0,4,95,13,'#1c2340',.16)
    br=math.sin(t*2.1+ph)*2
    dx=0
    if dance: dx=math.sin(t*5+ph)*14*dance;br+=abs(math.sin(t*5+ph))*-12*dance
    drop=105 if sit else 0
    if walk: br-=abs(math.sin(t*7))*7
    if hop: br-=abs(math.sin(t*6.2+ph))*26*hop
    # legs
    if legs:
        if sit:
            for sg in(-1,1):
                line(c,[(sg*40,-128),(sg*42,-14)],'#22262f' if 'half' in ex and sg<0 else lc,40);foot(sg*42,-14,sg) if not(bandage and sg>0) else [rr(c,sg*42-24,-34,54,38,16,'#ffffff'),line(c,[(sg*42-18,-20),(sg*42+22,-12)],'#c9d3dc',4),line(c,[(sg*42-18,-8),(sg*42+22,-26)],'#c9d3dc',4),rr(c,sg*42-20,-60,40,34,6,'#ffffff')]
        else:
            for sg in(-1,1):
                sw=math.sin(t*7+(PI if sg>0 else 0))*34 if walk else 0
                if hop:
                    if sg<0: k,f=(-22,-112+br*.5),(-14,-14+br);line(c,[(-24,-215+br),k,f],lc,42);foot(f[0],f[1],sg)
                    else: k,f=(62,-142+br),(58,-52+br);line(c,[(27,-215+br),k,f],shade(lc,.92),42);foot(f[0],f[1]-4,sg)
                    continue
                k=(sg*30+sw*.4+dx*.5,-112);f=(sg*32+sw,-14-(max(0,sw*.4*sg*-1) if walk else 0))
                if 'shorts' in ex:
                    line(c,[k,f],sk,27);line(c,[(k[0]+(f[0]-k[0])*.45,k[1]+(f[1]-k[1])*.45),f],tc,30);line(c,[(sg*27+dx,-215),(k[0],k[1]-14)],lc,48)
                else: line(c,[(sg*27+dx,-215),k,f],lc,42)
                foot(f[0],f[1],sg)
    if legs and 'pat=' in ex and not hop and not walk: legpat(c,ex,sit,dx)
    c.translate(dx,drop+br)
    if sit and legs:
        for sg in(-1,1): ell(c,sg*40,-222,32,27,shade('#22262f' if 'half' in ex and sg<0 else lc,1.12))
    hx0=face*7;hy=-498
    bob=math.sin(t*3.3+ph)*1.5+talk*3
    hd=lambda:(c.translate(hx0*.4,bob),c.translate(0,-425),c.rotate(math.sin(t*1.3+ph)*.018+(dance and math.sin(t*5+ph)*.07)),c.translate(0,425))
    # back hair
    c.save();hd()
    if hs in('long','braid'): rr(c,-78,-560,156,215 if hs=='long' else 150,60,shade(hc,.85))
    if hs=='bob': rr(c,-82,-565,164,150,58,shade(hc,.85))
    if hs=='curly':
        for a in range(11):
            an=PI*(.86+a*.128);ell(c,math.cos(an)*74,-488+math.sin(an)*72+(30 if a in(0,10) else 0),33,33,shade(hc,.88))
        for sg in(-1,1): ell(c,sg*78,-440,30,34,shade(hc,.88));ell(c,sg*72,-402,25,25,shade(hc,.88))
    if hs=='afro': ell(c,0,-530,112,104,hc)
    if hs=='bun': ell(c,0,-598,34,31,shade(hc,.9))
    if hs=='pony': c.save();c.translate(-60,-545);c.rotate(.35);ell(c,-22,48,27,72,shade(hc,.85));c.restore()
    c.restore()
    if 'uSkirt' in ex and legs and not sit:
        c.new_path();c.move_to(-60,-250);c.curve_to(-74,-170,-104,-90,-112,-26);c.curve_to(-50,-8,50,-8,112,-26);c.curve_to(104,-90,74,-170,60,-250);c.close_path();col(c,'#d9486e');c.fill()
        for q in(-60,-20,20,60): line(c,[(q*.55,-230),(q*1.35,-26)],'#b93359',4,.6)
        for i,(a_,b_) in enumerate(((-48,-196),(6,-206),(50,-180),(-22,-158),(28,-140),(-72,-118),(-30,-98),(18,-84),(70,-104),(-84,-52),(-46,-48),(0,-36),(46,-50),(86,-56))): [ell(c,a_+math.cos(k_*1.257)*8,b_+math.sin(k_*1.257)*8,7,7,'#ffffff' if i%2 else '#ffd84d') for k_ in range(5)];ell(c,a_,b_,5,5,'#e8752a')
    # skirt for dress
    if ts=='dress' and legs and not sit: poly(c,[(-58,-250),(58,-250),(88,-105),(-88,-105)],tc)
    if 'uGown' in ex and legs:
        c.new_path();c.move_to(-60,-262);c.curve_to(-70,-170,-150,-60,-158,-2);c.curve_to(-60,14,60,14,158,-2);c.curve_to(150,-60,70,-170,60,-262);c.close_path();col(c,tc);c.fill()
        for q in(-78,-28,28,78): line(c,[(q*.45,-240),(q*1.35,-14)],'#dcd6cb',4,.8)
        for q in range(7): ell(c,-120+q*40,-20-(q%2)*12,6,6,'#e9dcc6')
    # torso
    rr(c,-19,-442,38,50,14,sd)
    c.new_path();c.move_to(-30,-418);c.curve_to(-70,-412,-82,-396,-80,-360);c.line_to(-66,-206);c.curve_to(-40,-196,40,-196,66,-206);c.line_to(80,-360);c.curve_to(82,-396,70,-412,30,-418);c.curve_to(14,-404,-14,-404,-30,-418);c.close_path();col(c,tc);c.fill()
    if ts=='shirt':
        poly(c,[(-32,-422),(-4,-396),(-26,-376)],shade(tc,1.18));poly(c,[(32,-422),(4,-396),(26,-376)],shade(tc,1.18));line(c,[(0,-394),(0,-208)],td,3)
        for q in range(4): ell(c,7,-370+q*42,3.5,3.5,'#ffffff',.8)
    if ts=='blazer':
        poly(c,[(-28,-417),(28,-417),(0,-300)],'#fbf6ee');line(c,[(-28,-417),(0,-300),(28,-417)],td,9);line(c,[(0,-300),(0,-206)],td,3)
    if 'uTie' in ex: poly(c,[(-13,-404),(13,-404),(9,-380),(20,-318),(0,-296),(-20,-318),(-9,-380)],'#2f6fc4');line(c,[(-9,-380),(9,-380)],'#1d4f94',4);[line(c,[(-14,-346+q*16),(12,-356+q*16)],'#7fb0ea',4) for q in range(3)]
    if 'pat=' in ex and 'pj' in ex: toppat(c,ex)
    if ts=='sweater':
        for q in(-340,-318): line(c,[(-74,q),(74,q)],shade(tc,1.22),8)
        line(c,[(-28,-414),(-12,-404),(12,-404),(28,-414)],td,8)
    if ts=='hoodie':
        line(c,[(-34,-416),(-20,-398),(20,-398),(34,-416)],td,15);line(c,[(-12,-396),(-13,-352)],'#ffffff',4);line(c,[(12,-396),(13,-356)],'#ffffff',4);rr(c,-40,-268,80,46,14,td,.55)
    if ts=='dress':
        for q in range(9): ell(c,-52+(q%3)*52,-360+(q//3)*50,6,6,shade(tc,1.35),.7)
    if 'badge' in ex and pose not in('hold',):
        line(c,[(-24,-412),(0,-318),(24,-412)],'#1f7f8c',5);rr(c,-24,-322,48,34,5,'#ffffff');rr(c,-24,-322,48,10,4,'#1f7f8c');line(c,[(-14,-301),(14,-301)],'#9aa3b5',4)
    # soft side shade on the torso
    c.save();c.new_path();c.move_to(-30,-418);c.curve_to(-70,-412,-82,-396,-80,-360);c.line_to(-66,-206);c.curve_to(-40,-196,40,-196,66,-206);c.line_to(80,-360);c.curve_to(82,-396,70,-412,30,-418);c.close_path();c.clip()
    g_=cairo.LinearGradient(-80,0,80,0);g_.add_color_stop_rgba(0,1,1,1,.10);g_.add_color_stop_rgba(.5,0,0,0,0);g_.add_color_stop_rgba(1,.08,.08,.2,.17);c.set_source(g_);c.paint()
    if 'uCoat' in ex:
        for sg in(-1,1): poly(c,[(sg*30,-420),(sg*8,-300),(sg*14,-196),(sg*90,-196),(sg*90,-420)],'#fbfcfd');line(c,[(sg*27,-416),(sg*9,-300),(sg*13,-200)],'#c7d0da',4)
        rr(c,24,-300,34,5,2,'#c7d0da');line(c,[(-30,-415),(-26,-352),(-4,-330)],'#39465e',6);line(c,[(30,-415),(26,-352),(-4,-330)],'#39465e',6);line(c,[(-4,-330),(-4,-296)],'#39465e',6);ell(c,-4,-290,13,13,'#8d98aa');ell(c,-4,-290,7,7,'#dfe4ea')
    if 'uScrub' in ex:
        poly(c,[(-26,-420),(26,-420),(0,-372)],shade(sk,.93));line(c,[(-28,-418),(0,-370),(28,-418)],shade(tc,1.25),8);rr(c,18,-350,40,44,6,shade(tc,.9));rr(c,33,-343,10,30,2,'#ffffff');rr(c,23,-333,30,10,2,'#ffffff')
        line(c,[(-40,-352),(-40,-330)],'#dfe4ea',4);ell(c,-40,-322,10,10,'#ffffff')
    if 'uPilot' in ex:
        poly(c,[(-26,-420),(26,-420),(0,-320)],'#ffffff');poly(c,[(-9,-404),(9,-404),(6,-335),(0,-322),(-6,-335)],'#1b2233')
        for sg in(-1,1):
            line(c,[(sg*28,-418),(0,-318)],shade(tc,.6),8)
            for q in range(3): rr(c,sg*62-15,-404+q*10,30,5,2,'#f2c230')
        line(c,[(0,-318),(0,-206)],shade(tc,.6),4);poly(c,[(-62,-336),(-40,-326),(-18,-336),(-36,-318),(-44,-318)],'#f2c230')
        for q in range(3): ell(c,12,-296+q*32,5,5,'#f2c230')
    if 'uFarm' in ex:
        rr(c,-48,-338,96,150,12,'#3f659c')
        for sg in(-1,1): line(c,[(sg*40,-332),(sg*46,-420)],'#3f659c',17);ell(c,sg*39,-326,6,6,'#f2c230')
        rr(c,-26,-304,52,42,8,'#335485')
    if 'uFoot' in ex:
        line(c,[(-26,-416),(0,-386),(26,-416)],'#ffffff',8);T_(c,'9',0,-270,84,'#ffffff')
    if 'n=' in ex:
        line(c,[(-26,-416),(0,-386),(26,-416)],'#ffffff',8);T_(c,re.search(r'n=(\d+)',ex).group(1),0,-270,84,'#ffffff')
    if 'uSling' in ex:
        line(c,[(-46,-412),(62,-238)],'#6b4a34',13);line(c,[(-46,-412),(62,-238)],'#8a6246',5);rr(c,24,-262,74,62,12,'#6b4a34');rr(c,24,-262,74,30,12,'#8a6246');rr(c,54,-240,14,14,3,'#f2c230')
    if 'uRef' in ex:
        poly(c,[(-26,-418),(0,-388),(26,-418)],'#ffd84d');line(c,[(-22,-412),(0,-330),(22,-412)],'#ffd84d',4);rr(c,-14,-336,30,18,8,'#d6293a');rr(c,26,-350,34,40,4,'#ffd84d')
    if 'uApron' in ex:
        q_=re.search(r'ap=(#\w{6})',ex);q_=q_.group(1) if q_ else '#c8453c';rr(c,-46,-352,92,170,12,q_)
        for sg in(-1,1): line(c,[(sg*38,-346),(sg*30,-420)],q_,11)
        rr(c,-28,-276,56,44,8,shade(q_,.84))
    c.restore()
    # arms
    (rx,ry),(lx,ly)=POSES[pose]
    if pose=='wave': rx+=math.sin(t*9)*24
    if pose=='clap': q=abs(math.sin(t*9))*20;rx+=q;lx-=q
    if pose=='open': ry+=math.sin(t*2.4)*8;ly+=math.sin(t*2.4+1)*8
    if pose=='eat': ry+=math.sin(t*3)*7
    if pose in('up',) or dance:
        ry+=math.sin(t*5+ph)*24;ly+=math.sin(t*5+ph+2)*24
    if walk: ry+=0;rx+=math.sin(t*7)*20;lx+=math.sin(t*7)*20
    if face<0 and pose in('point','show','wave','stick','give'): (rx,ry),(lx,ly)=(-lx,ly),(-rx,ry)
    front=pose in('hold','clap','self','eat','shy','desk')
    def arm(sg,h):
        sh=(sg*68,-384);e,h=ik(sh,h,98,94,sg*(1 if h[1]>-420 else -1)*(1 if pose=='open' and not dance else -1))
        if ts not in('tee','dress'): line(c,[sh,e,h],'#dde5ec' if 'uCoat' in ex else td,38)
        else:
            line(c,[sh,e,h],sk,27);m=(sh[0]+(e[0]-sh[0])*.6,sh[1]+(e[1]-sh[1])*.6);line(c,[sh,m],td,40)
        if 'uCap' in ex and sg>0: m=(sh[0]+(e[0]-sh[0])*.62,sh[1]+(e[1]-sh[1])*.62);n_=(sh[0]+(e[0]-sh[0])*.78,sh[1]+(e[1]-sh[1])*.78);c.new_path();c.move_to(*m);c.line_to(*n_);col(c,'#ffd84d');c.set_line_width(44);c.set_line_cap(0);c.stroke()
        if gloves:
            a_=math.atan2(h[1]-e[1],h[0]-e[0]);c.save();c.translate(*h);c.rotate(a_)
            for q in range(4): line(c,[(8,-20+q*13),(40,-25+q*16.5)],'#e8432f',17)
            line(c,[(-2,-20*sg),(20,-40*sg)],'#e8432f',17);ell(c,4,0,29,30,'#e8432f');ell(c,8,0,17,19,'#ffffff',.92);rr(c,-36,-22,24,44,8,'#1d2b45');c.restore();return h
        ell(c,h[0],h[1],19,19,sk);return h
    if pose=='hold' or item=='book':
        notebook(c,0,-318,1.15,0,True) if pose=='hold' else None
    hl=arm(-1,(lx,ly));hr=arm(1,(rx,ry)) if pose not in('shh','phone') else (0,0)
    if item=='stick':
        q_=hr if face>=0 else hl;line(c,[(q_[0],q_[1]-10),(q_[0]+(6 if face>=0 else -6),4-drop-br)],'#7a4a2c',11);line(c,[(q_[0]-22,q_[1]-10),(q_[0]+16,q_[1]-10)],'#7a4a2c',13);ell(c,q_[0],q_[1],17,17,sk)
    if item=='closed': notebook(c,hr[0] if face>=0 else hl[0],(hr if face>=0 else hl)[1]-34,1.0,.1)
    if item=='sushi':
        c.save();c.translate(0,-278);rr(c,-70,-18,140,38,8,'#3a2520')
        for q in range(4): ell(c,-48+q*32,-14,13,11,'#ffffff');ell(c,-48+q*32,-18,9,6,['#f27d52','#e24b4b'][q%2])
        c.restore()
    if 'uScarf' in ex: q_=re.search(r'sc=(#\w{6})',ex);q_=q_.group(1) if q_ else '#2f6fc4';rr(c,-46,-440,92,36,17,q_);rr(c,12,-420,32,96,8,q_);[line(c,[(14,q),(42,q)],'#ffffff',5,.85) for q in(-392,-366,-340)]
    if 'uBow' in ex: poly(c,[(0,-398),(-36,-420),(-36,-376)],'#d6293a');poly(c,[(0,-398),(36,-420),(36,-376)],'#d6293a');ell(c,0,-398,9,10,'#a81f2d')
    # head
    c.save();hd()
    f=face*13+look*4
    for sg in(-1,1): ell(c,sg*67-face*6,hy+4,13,17,sd)
    c.new_path();c.move_to(-67,hy-14);c.curve_to(-70,hy-94,70,hy-94,67,hy-14);c.curve_to(67,hy+48,36,hy+76,0,hy+76);c.curve_to(-36,hy+76,-67,hy+48,-67,hy-14);c.close_path();col(c,sk);c.fill()
    if 'beard' in ex:
        c.new_path();c.move_to(-66,hy+4);c.curve_to(-64,hy+58,-36,hy+88,0,hy+88);c.curve_to(36,hy+88,64,hy+58,66,hy+4);c.curve_to(50,hy+22,34,hy+20,f+0,hy+20);c.curve_to(-34,hy+20,-50,hy+22,-66,hy+4);c.close_path();col(c,shade(hc,.95));c.fill()
    if 'beard' not in ex:
     for sg in(-1,1): ell(c,sg*41+f*.8,hy+25,14,9,'#ef6f6a',.55 if blush else .24)
    blink=((t*1.0+ph*1.7)%3.7)<.13 or tired>2
    sad=mood=='sad' or mood=='nervous'
    for sg in(-1,1):
        ex_=sg*25+f;ey=hy+2
        if blink: line(c,[(ex_-9,ey),(ex_+9,ey)],'#2a2230',5)
        elif mood=='laugh': curve(c,[(ex_-11,ey+4),(ex_-6,ey-9),(ex_+6,ey-9),(ex_+11,ey+4)],'#2a2230',5.5)
        else:
            ell(c,ex_+look*2,ey,8.5,11.5 if mood!='wow' else 14,'#2a2230');ell(c,ex_+3+look*2,ey-4,3,3.6,'#ffffff')
        if tired:
            curve(c,[(ex_-11,ey+17),(ex_-5,ey+22),(ex_+5,ey+22),(ex_+11,ey+17)],shade(sk,.74),4)
            if tired>1 and mood not in('laugh','wow') and not blink: c.rectangle(ex_-14,ey-16,28,15);col(c,sk);c.fill();line(c,[(ex_-12,ey-1),(ex_+12,ey-1)],'#2a2230',4.5)
        by=ey-(27 if mood!='wow' else 35)
        bi,bo=(by-6,by+4) if sad else (by+10,by-3) if mood=='serious' else (by,by)
        if sg>0: curve(c,[(ex_-13,bi),(ex_-5,bi-5),(ex_+5,bo-5),(ex_+14,bo+2)],shade(hc,.8) if 'old' not in ex else '#b9b2b0',6)
        else: curve(c,[(ex_-14,bo+2),(ex_-5,bo-5),(ex_+5,bi-5),(ex_+13,bi)],shade(hc,.8) if 'old' not in ex else '#b9b2b0',6)
        if 'glasses' in ex: c.new_path();c.arc(ex_,ey+1,20,0,2*PI);col(c,'#3a3346');c.set_line_width(4);c.stroke()
    if 'glasses' in ex: line(c,[(f-6,hy),(f+6,hy)],'#3a3346',4)
    if 'old' in ex:
        for sg in(-1,1): curve(c,[(sg*30+f,hy+30),(sg*36+f,hy+36),(sg*36+f,hy+44),(sg*31+f,hy+50)],sd,3)
    curve(c,[(f*1.25-3,hy+8),(f*1.25+7,hy+20),(f*1.25+4,hy+24),(f*1.25-5,hy+23)],shade(sk,.74),4)
    if nose: ell(c,f*1.25,hy+18,19,18,'#e02b2b');ell(c,f*1.25-6,hy+11,5,4,'#ffffff',.8)
    if 'mous' in ex: curve(c,[(f-21,hy+37),(f-9,hy+25),(f+9,hy+25),(f+21,hy+37)],shade(hc,.95),9)
    my=hy+43
    if talk>.12:
        w=15+5*math.sin(t*8.7+ph);h=4+15*min(1,talk)
        ell(c,f,my+3,w,h,'#7a2430')
        if h>9:
            c.save();c.new_path();c.save();c.translate(f,my+3);c.scale(w,h);c.arc(0,0,1,0,2*PI);c.restore();c.clip();ell(c,f,my+3+h,w*.8,h*.7,'#e8707a');c.rectangle(f-w,my+3-h,2*w,h*.42);col(c,'#ffffff');c.fill();c.restore()
    elif mood=='laugh':
        c.new_path();c.move_to(f-24,my-6);c.curve_to(f-20,my+24,f+20,my+24,f+24,my-6);c.close_path();col(c,'#7a2430');c.fill();rr(c,f-19,my-6,38,8,3,'#ffffff')
    elif mood=='sad': curve(c,[(f-16,my+9),(f-8,my-3),(f+8,my-3),(f+16,my+9)],'#8a3a3a',5)
    elif mood=='nervous': curve(c,[(f-16,my+3),(f-6,my-5),(f+5,my+9),(f+16,my)],'#8a3a3a',5)
    elif mood=='serious': curve(c,[(f-15,my+4),(f-6,my+1),(f+6,my+1),(f+15,my+4)],'#8a3a3a',5)
    elif mood=='wow': ell(c,f,my+3,8,10,'#7a2430')
    else: curve(c,[(f-19,my-3),(f-10,my+11),(f+10,my+11),(f+19,my-3)],'#8a3a3a',5)
    # front hair
    col(c,hc);c.new_path()
    if hs in('short','side','tousle','bob','long','pony','bun','braid','curlys','curly','afro'):
        top=hy-88
        c.move_to(-72,hy-2);c.curve_to(-86,top+4,-40,top-14,0,top-12);c.curve_to(44,top-14,86,top+6,72,hy-2)
        if hs in('short',): c.curve_to(66,hy-34,52,hy-44,40,hy-46);c.line_to(-40,hy-46);c.curve_to(-52,hy-44,-66,hy-34,-72,hy-2)
        elif hs in('side',): c.curve_to(66,hy-30,56,hy-40,48,hy-48);c.curve_to(10,hy-34,-30,hy-46,-42,hy-62);c.curve_to(-56,hy-44,-64,hy-30,-72,hy-2)
        elif hs=='tousle':
            c.curve_to(68,hy-28,60,hy-36,54,hy-44)
            for px in(34,12,-10,-32,-52): c.line_to(px+12,hy-34-(px%3)*4);c.line_to(px,hy-54)
            c.curve_to(-62,hy-38,-68,hy-24,-72,hy-2)
        elif hs=='bob': c.curve_to(70,hy-24,64,hy-34,60,hy-38);c.line_to(-60,hy-38);c.curve_to(-64,hy-34,-70,hy-24,-72,hy-2)
        else: c.curve_to(60,hy-30,34,hy-52,14,hy-62);c.curve_to(-20,hy-46,-56,hy-36,-72,hy-2)
        c.close_path();c.fill()
    if hs=='tousle':
        for px,r in((-40,.5),(-10,.1),(22,-.3),(48,-.6)): c.save();c.translate(px,hy-92);c.rotate(-r);poly(c,[(-20,14),(2,-18),(20,14)],hc);c.restore()
    if hs in('bob',):
        for sg in(-1,1): rr(c,sg*68-13,hy-40,26,92,12,hc)
    if hs=='long':
        for sg in(-1,1): rr(c,sg*71-13,hy-34,26,150,13,hc)
    if hs=='braid':
        for q in range(6): ell(c,70+q*2,hy+16+q*27,16-q,17,hc)
        rr(c,64,hy+172,26,9,4,'#e8486a')
    if hs in('curlys','curly','afro'):
        for q in range(7): ell(c,-60+q*20,hy-66-14*math.sin(q/6*PI),20,20,hc)
    if 'hPilot' in ex:
        c.new_path();c.move_to(-84,hy-58);c.curve_to(-112,hy-122,-40,hy-128,0,hy-134);c.curve_to(40,hy-128,112,hy-122,84,hy-58);c.close_path();col(c,'#22304f');c.fill();rr(c,-80,hy-74,160,28,8,'#151d31');line(c,[(-76,hy-62),(76,hy-62)],'#f2c230',5)
        c.new_path();c.move_to(-72,hy-48);c.curve_to(-40,hy-26,40,hy-26,72,hy-48);c.close_path();col(c,'#0f1422');c.fill();ell(c,0,hy-92,13,13,'#f2c230');line(c,[(-30,hy-92),(30,hy-92)],'#f2c230',5)
    if 'hChef' in ex:
        for q in(-46,0,46): ell(c,q,hy-128,42,40,'#ffffff')
        rr(c,-66,hy-116,132,62,10,'#ffffff');line(c,[(-60,hy-60),(60,hy-60)],'#d5dde4',6)
    if 'hFarm' in ex:
        ell(c,0,hy-52,128,21,'#d9a94a');c.new_path();c.move_to(-68,hy-56);c.curve_to(-62,hy-138,62,hy-138,68,hy-56);c.close_path();col(c,'#ebc063');c.fill();line(c,[(-67,hy-64),(67,hy-64)],'#a8452a',13)
        for q in(-40,-14,12,38): line(c,[(q,hy-108),(q-3,hy-76)],'#d9a94a',3)
    if 'hCap' in ex:
        c.new_path();c.move_to(-76,hy-46);c.curve_to(-86,hy-128,86,hy-128,76,hy-46);c.close_path();col(c,'#e8752a');c.fill();c.new_path();c.move_to(-34+f*4,hy-52);c.curve_to(0+f*4,hy-66,70+f*3,hy-60,84+f*2,hy-40);c.curve_to(50+f*2,hy-34,0+f*2,hy-36,-38+f*4,hy-40);c.close_path();col(c,'#b9571a');c.fill();rr(c,-22+f,hy-102,44,28,6,'#ffffff')
    if 'hFlower' in ex:
        for q in range(7): an=PI*(1.14+q*.12);x_,y_=math.cos(an)*74,hy-30+math.sin(an)*66;[ell(c,x_+math.cos(b_*1.257)*9,y_+math.sin(b_*1.257)*9,8,8,['#ffffff','#f6b7c4'][q%2]) for b_ in range(5)];ell(c,x_,y_,6,6,'#f2c230')
    if 'hTaxi' in ex:
        c.new_path();c.move_to(-74,hy-52);c.curve_to(-84,hy-122,64,hy-124,74,hy-52);c.close_path();col(c,'#3a4152');c.fill();c.new_path();c.move_to(-10+f*3,hy-54);c.curve_to(20+f*3,hy-60,86+f,hy-54,92+f,hy-42);c.curve_to(60,hy-38,20,hy-40,-14+f*3,hy-44);c.close_path();col(c,'#2a3040');c.fill()
    if 'hBand' in ex: c.new_path();c.move_to(-73,hy-52);c.curve_to(-40,hy-66,40,hy-66,73,hy-52);c.line_to(72,hy-34);c.curve_to(40,hy-48,-40,hy-48,-72,hy-34);c.close_path();col(c,'#2f6fc4');c.fill()
    if 'hParty' in ex:
        poly(c,[(-44,hy-84),(44,hy-84),(6,hy-190)],'#d6293a');poly(c,[(-30,hy-110),(36,hy-104),(28,hy-128),(-19,hy-134)],'#ffd84d');poly(c,[(-8,hy-158),(18,hy-154),(12,hy-172),(-2,hy-172)],'#ffd84d');[ell(c,6+math.cos(q)*12,hy-192+math.sin(q)*12,9,9,'#ffffff') for q in range(6)]
    c.restore()
    if pose=='phone': line(c,[(70,-384),(142,-322),(92,-436)],td,36);c.save();c.translate(84,-478);c.rotate(.12);rr(c,-9,-46,20,92,8,'#0d1322');c.restore();ell(c,90,-458,20,20,sk)
    if pose=='shh': line(c,[(70,-384),(116,-318),(44,-376)],td,36);line(c,[(24,-392),(7,-456)],shade(sk,.8),17);line(c,[(24,-392),(7,-456)],sk,12);ell(c,30,-386,20,20,sk)
    if item=='pizza':
        c.save();c.translate(hr[0]-4,hr[1]-16);c.rotate(-.5);poly(c,[(-30,-26),(30,-26),(0,42)],'#f4c04c');rr(c,-34,-36,68,16,8,'#c98540');ell(c,-8,-8,8,8,'#c8402f');ell(c,9,4,7,7,'#c8402f');c.restore()
    c.restore()
def duck(c,x,y,s=1,f=1,cl='#ffffff'):
    c.save();c.translate(x,y);c.scale(s*f,s);ell(c,0,0,17,11,cl);poly(c,[(-12,-4),(-24,-12),(-14,6)],cl);ell(c,12,-12,9,9,cl);poly(c,[(19,-15),(31,-10),(19,-7)],'#f08a24');ell(c,14,-14,2.2,2.2,'#1d2b45');c.restore()
def motif(c,ex,x,y,i,s=1):
    p=re.search(r'pat=(\w+)',ex).group(1);k=re.search(r'pc=(#\w{6})',ex);k=k.group(1) if k else '#ffffff'
    if p=='duck': duck(c,x,y,.82*s,1 if i%2 else -1,k)
    elif p=='dot': ell(c,x,y,8*s,8*s,k)
    elif p=='moon': ell(c,x,y,11*s,11*s,k);ell(c,x+5*s,y-3*s,9*s,9*s,re.search(r'pg=(#\w{6})',ex).group(1))
    elif p=='star': poly(c,[(x+math.sin(a*PI/5)*(13 if a%2==0 else 5.5)*s,y-math.cos(a*PI/5)*(13 if a%2==0 else 5.5)*s) for a in range(10)],k)
    elif p=='heart': ell(c,x-5*s,y-3*s,6.5*s,6.5*s,k);ell(c,x+5*s,y-3*s,6.5*s,6.5*s,k);poly(c,[(x-11*s,y),(x+11*s,y),(x,y+13*s)],k)
def legpat(c,ex,sit,dx=0):
    for sg in((1,) if 'half' in ex else (-1,1)):
        for i,y in enumerate((-108,-74,-40) if sit else (-196,-160,-124,-88,-52)): motif(c,ex,(41 if sit else 29+i*.7)*sg+(5 if i%2 else -5)+dx,y,i+(sg>0))
def toppat(c,ex):
    c.save();c.new_path();c.move_to(-30,-418);c.curve_to(-70,-412,-82,-396,-80,-360);c.line_to(-66,-206);c.curve_to(-40,-196,40,-196,66,-206);c.line_to(80,-360);c.curve_to(82,-396,70,-412,30,-418);c.close_path();c.clip()
    for i in range(15): motif(c,ex,-52+(i%4)*36+(18 if (i//4)%2 else 0),-376+(i//4)*46,i)
    c.restore()
def T_(c,s,x,y,z,h):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);e=c.text_extents(s);col(c,h);c.move_to(x-e[4]/2,y);c.show_text(s)
def hash_(n): return sum((i+3)*ord(ch)*7 for i,ch in enumerate(n))

for k_ in list(K): K[k_]=K[k_][:7]+(K[k_][7].replace('badge','').strip(),)
K['Adam']=('#f4ccb0','#6b4a30','short','#4f5d73','sweater','#30343f',1.2,'beard')
K['Rosa']=('#e0aa82','#e9e5e2','bun','#7a3f94','blazer','#4a3560',.95,'old')
# lesson 2: people with jobs
K['Omar']=('#c48a5e','#4a4246','curlys','#5d7f6a','sweater','#4a4038',1.05,'beard')
K['Emma']=('#f8d6c0','#a8452a','long','#34405c','blazer','#2a3046',.99,'glasses')
K['Liam']=('#eebc96','#c98a3c','tousle','#c8553d','shirt','#3f659c',1.05,'uFarm')
K['Hanna']=('#f7d3bb','#e6c06a','bob','#2fa39b','tee','#2fa39b',.98,'uScrub')
K['Leila']=('#dba57c','#6a5c60','long','#a8506a','dress','#7a3d50',.96,'')
K['Doctor']=('#7a4a30','#1b1312','bun','#5aa6d6','shirt','#39465e',.99,'uCoat')
K['Nurse']=('#efc69e','#1f1a22','short','#2fa39b','tee','#2fa39b',1.02,'uScrub')
K['Pilot']=('#e2ad84','#4a2c20','bob','#22304f','blazer','#22304f',.98,'uPilot hPilot')
K['PilotM']=('#f4ccb0','#8a6a48','short','#22304f','blazer','#22304f',1.04,'uPilot hPilot')
K['Farmer']=('#f0c3a0','#b9a27a','short','#c8553d','shirt','#3f659c',1.03,'uFarm hFarm')
K['Foot']=('#8a5636','#1d1614','short','#1f8a5b','tee','#ffffff',1.05,'uFoot')
K['Taxi']=K['Omar'][:7]+('beard hTaxi',)
K['Office']=K['Emma']
K['Doctor2']=K['Doctor'];K['DoctorM']=('#e9bf94','#221c1e','side','#5aa6d6','shirt','#39465e',1.03,'uCoat glasses')
K['Teacher']=K['Armin']
def bag(c,x,y,s=1,color='#2c2f3a',flags=None,tr=False):
    """standing suitcase, base at y"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,4,92,11,'#1c2340',.18)
    rr(c,-26,-268,52,62,12,'#8d94a3');rr(c,-15,-258,30,54,8,'#dfe3ea',.6)
    for q in(-52,52): ell(c,q,-5,11,11,'#15171d')
    rr(c,-82,-222,164,212,20,color);rr(c,-82,-222,164,212,20,'#ffffff',.05)
    for q in(-44,0,44): rr(c,q-3,-206,6,180,3,'#ffffff',.09)
    if flags:
        import base
        for i,k in enumerate(flags): c.save();c.translate([-42,8,44,-30,30,-46,12,46,-20,30][i],[-186,-182,-150,-142,-112,-100,-76,-66,-46,-34][i]);c.rotate([-.2,.12,-.1,.15,.22,-.12,-.18,.1,.08,-.15][i]);base.dflag(c,k,-20,-15,40);c.restore()
    c.restore()
K['Doctor0']=K['Doctor'][:7]+('',);K['Pilot0']=K['PilotM'][:7]+('uPilot',);K['Foot0']=('#8a5636','#1d1614','short','#c9d2da','tee','#39465e',1.05,'')
K['FarmerF']=('#e2ad84','#4a2c20','braid','#c8553d','shirt','#3f659c',.98,'uFarm hFarm')
K['NurseF']=('#7a4a30','#1d1614','bob','#2fa39b','tee','#2fa39b',.98,'uScrub')
K['LeilaH']=K['Leila'][:3]+('#b9d7e6','tee','#b9d7e6',.96,'')
K['LeilaQ']=K['Leila']

# lesson 3: Cafe Mondo and the football teams
G_='#1f8a5b';B_='#2f6fc4'
K['Enzo']=('#e6b48e','#9a9a9e','side','#f3efe6','shirt','#3a3a48',1.0,'mous uApron old')
K['Carla']=('#c08a60','#33211b','curly','#e08a2c','dress','#7a3d50',.96,'')
K['Leo']=('#d6a077','#2a1c18','curlys',B_,'tee','#ffffff',1.08,'n=10 shorts uCap')
K['LeoC']=K['Leo'][:3]+('#f3efe6','shirt','#3a3a48',1.08,'uApron hChef')
K['LeoB']=K['Leo'][:3]+(G_,'tee','#ffffff',.72,'n=10 shorts')
K['Ref']=('#e2ad84','#6a3f24','pony','#2a2d38','tee','#2a2d38',1.0,'uRef shorts')
for i_,(n_,sk_,hc_,hs_,ht_,e_) in enumerate((('Es1','#e9bb95','#2b1d18','side',1.03,'beard'),('Es2','#e6b48e','#3a241b','pony',.97,''),('Mx1','#c98f62','#1f1715','short',1.0,'mous'),('Mx2','#b97c52','#1e1615','braid',.95,''),('Jp1','#f0cba6','#1f1a22','side',1.0,'glasses'),('Jp2','#f5d2b2','#1f1a22','bob',.95,''),('Pl1','#f6cfb4','#d9b25a','short',1.08,''),('Pl2','#f8d6c0','#c98a3c','bun',1.0,''),('Th1','#dba57c','#17131a','tousle',.98,''),('Th2','#e2ad84','#17131a','long',.94,''))):
    K[n_]=(sk_,hc_,hs_,G_,'tee','#ffffff',ht_,'n=%d shorts %s'%(i_+2 if i_<8 else i_+3,e_))
for i_,(n_,sk_,hc_,hs_,ht_,e_) in enumerate((('Bl1','#f6cfb4','#a8452a','short',1.08,''),('Bl2','#7a4a30','#1b1312','curlys',1.1,''),('Bl3','#f3c9ac','#d9b25a','bob',1.02,''),('Bl4','#c48a5e','#1f1715','side',1.06,'beard'),('Bl5','#8a5636','#1b1312','bun',1.03,''),('Bl6','#eebc96','#5a3a28','tousle',1.1,''))):
    K[n_]=(sk_,hc_,hs_,B_,'tee','#ffffff',ht_,'n=%d shorts %s'%(i_+2,e_))
K['BlK']=('#f4ccb0','#3a241b','short','#8a4f9e','tee','#2a2d38',1.08,'n=1 shorts')

# lesson 4: the wrong number
K['Grace']=('#8a5636','#1b1312','curly','#1f7f8c','hoodie','#2f3a55',.99,'hCap')
K['Black']=('#f0c9ae','#b9b4b0','short','#6b5aa8','sweater','#3a3a48',1.02,'old glasses mous')
K['HannaE']=K['Hanna'][:3]+('#e58aa0','sweater','#46506e',.98,'')
K['LiamE']=K['Liam'][:3]+('#7d9a5a','sweater','#3f659c',1.05,'')
K['Bride']=K['Hanna'][:3]+('#fbf8f2','dress','#fbf8f2',.98,'uGown hFlower')
K['Groom']=K['Liam'][:3]+('#34507a','blazer','#2a3046',1.05,'uBow')
K['Mama']=('#f3ccb2','#e9e5e2','bun','#a8506a','sweater','#4a3560',.94,'old')
K['ArminS']=K['Armin'][:7]+('uScarf',)
K['ArminB']=K['Armin'][:7]+('uBow',)
K['GraceP']=K['Grace'][:3]+('#d9604a','dress','#a8452a',.99,'')
K['YukiP']=K['Yuki'][:3]+('#8a6fb8','dress','#5a4688',.93,'')
K['Young']=('#e6b892','#3a241b','side','#6a7f94','shirt','#3a3a48',1.03,'')
K['Mary']=K['Mama']

# lesson 5: the man in the photo
K['LiMom']=('#f3c8a6','#b9a08a','bob','#4b78a8','dress','#35506f',.95,'old')
K['LiDad']=('#e9b892','#c9c4bd','tousle','#7d5a3c','blazer','#4a4038',1.06,'old mous')
K['LiSis']=('#f0c09a','#c98a3c','long','#2f9a7a','dress','#1f6a54',.98,'')
K['LiHus']=('#8a5636','#1b1312','curlys','#6b5aa8','shirt','#2f3240',1.07,'glasses')
K['LiSon']=('#c08a60','#5a3420','curlys','#f0a32f','tee','#2f5f8a',.60,'')
K['LiDau']=('#c9946c','#6a3f24','braid','#e8708a','dress','#e8708a',.70,'')
K['BlackJ']=K['Black'][:3]+('#22304f','blazer','#22304f',1.02,'old glasses mous uBow')
K['BlackP']=K['Black'][:3]+('#8fb0d0','shirt','#8fb0d0',1.02,'old glasses mous')
K['ArtY']=K['Young'][:3]+('#2f4f7a','sweater','#22304f',1.03,'')
K['MaryG']=('#f3ccb2','#a8713c','braid','#d9604a','dress','#8a3a30',.74,'')
K['ParM']=('#f0c6aa','#5a3a28','bun','#5a8a6a','dress','#3f6a50',.96,'')
K['ParF']=('#e6b892','#3a2a20','short','#6a5a4a','blazer','#3a3a48',1.04,'mous')
POSES['horn']=((58,-436),(-20,-420))
POSES['give']=((150,-330),(-86,-198))
def trumpet(c,x,y,s=1,f=1,rot=0):
    """mouthpiece at x,y; the bell looks to the right for f=1"""
    c.save();c.translate(x,y);c.rotate(rot*f);c.scale(s*f,s);g='#e8b030';d='#b57e1c'
    line(c,[(0,0),(150,0)],d,13);line(c,[(0,-1),(150,-2)],g,9);rr(c,-6,-8,12,16,4,d);rr(c,44,2,74,32,15);col(c,d);c.set_line_width(10);c.stroke();rr(c,44,1,74,32,15);col(c,g);c.set_line_width(6);c.stroke()
    for q in(62,80,98): rr(c,q-6,-22,12,46,4,'#f6d272');rr(c,q-4,-32,8,12,3,'#fff3c4')
    c.new_path();c.move_to(140,-6);c.curve_to(168,-8,182,-20,192,-38);c.line_to(192,36);c.curve_to(182,18,168,6,140,5);c.close_path();col(c,g);c.fill();ell(c,192,-1,8,37,d);ell(c,193,-1,5,29,'#8a5a12');c.restore()

# lesson 6: Lost and Found
K['Dora']=('#c58d66','#b3adb0','curlys','#8c3f4c','blazer','#33404f',.96,'old glasses badge')
K['HannaT']=K['Hanna'][:3]+('#e58aa0','sweater','#46506e',.98,'')
K['LiamT']=K['Liam'][:3]+('#6f8f52','sweater','#3f659c',1.05,'')
K['ArminT']=K['Armin'][:7]+('uSling',)
K['Dora2']=K['Dora'][:7]+('old glasses',)
K['OldM']=('#f0c9ae','#e9e5e2','short','#5a7a8a','sweater','#3a3a48',1.0,'beard old')
K['GirlL']=('#f3c9ac','#8a4b2c','pony','#d6293a','dress','#8a2b34',.72,'')
K['HanF']=('#f3ccb2','#c9a24a','side','#5a6a7a','blazer','#3a3a48',1.03,'mous')
POSES['back']=((120,-250),(-140,-420))
K['Station']=('#ffffff','#ffffff','short','#2f6f9f','tee','#ffffff',1.0,'')

# lesson 7: at the doctor's
POSES['stick']=((112,-236),(-86,-198))
POSES['handR']=((125,-215),(-86,-198));POSES['handL']=((86,-198),(-125,-269))
K['ArminF']=K['Armin'][:7]+('uSling uSock',)
K['ArminW']=K['Armin'][:7]+('uSling uBand',)
K['Tom']=('#8a5636','#1d1614','short','#2f8f9f','tee','#2f8f9f',1.06,'uScrub beard sh=#f4f1ea')
K['Walter']=('#f0c9ae','#e4e1dd','side','#c8553d','hoodie','#3a4a6a',1.04,'old mous sh=#f4f1ea')
K['WalterS']=K['Walter'][:7]+('old mous hBand sh=#f4f1ea',)
K['Nora']=('#e2ad84','#a9a6ab','bob','#8a5fb0','tee','#3a3a48',.96,'old sh=#d6293a')
K['NoraD']=K['Nora'][:3]+('#8a5fb0','shirt','#3a3a48',.96,'old uCoat sh=#d6293a')
K['Bea']=('#f6d8c4','#f4f1ee','bun','#e58aa0','sweater','#5a6a8a',.80,'old glasses sh=#f4f1ea')
K['BeaP']=K['Bea'][:7]+('old glasses hParty sh=#f4f1ea',)
K['Son']=('#f0c9ae','#d9d6d3','side','#7d9a5a','sweater','#4a4038',1.0,'old mous')
K['Class']=('#ffffff','#ffffff','short','#6a7f94','tee','#ffffff',1.0,'')
for i_,(sk_,hc_,hs_,tc_,ts_,lc_,ht_,e_) in enumerate((('#7a4a30','#d8d5d2','curlys','#2f9a7a','tee','#3a3a48',1.05,'glasses'),('#f5d2b2','#cfcbc8','bun','#e0a23c','tee','#46506e',.93,''),('#c48a5e','#e9e5e2','short','#4b78a8','hoodie','#3a4a6a',1.02,'beard'),('#f3ccb2','#b9b4b0','long','#d9604a','sweater','#3a3a48',.95,''),('#efc69e','#d9d6d3','side','#5a8a6a','sweater','#4a4038',.99,'glasses mous'),('#8a5636','#c9c5c2','afro','#c86a9a','tee','#2f3a55',.96,''),('#f7d5bf','#e9e5e2','curly','#5b7fc4','hoodie','#46506e',.92,'glasses'))):
    K['Se%d'%i_]=(sk_,hc_,hs_,tc_,ts_,lc_,ht_,'old sh=#f4f1ea '+e_)
for i_,(sk_,hc_,hs_,tc_,ts_,lc_,ht_,e_) in enumerate((('#f3c9ac','#8a4b2c','long','#5a8a6a','sweater','#3a4a70',.98,''),('#c98f62','#1f1715','short','#6b5aa8','shirt','#3a3340',1.0,'mous'),('#7a4a30','#1b1312','bun','#e0a23c','dress','#a8452a',.98,''),('#f6cfb4','#c98a3c','side','#3f7fb8','hoodie','#30343f',1.05,'beard'),('#f5d2b2','#1f1a22','bob','#c86a7a','blazer','#3b4468',.94,'glasses'))):
    K['Wa%d'%i_]=(sk_,hc_,hs_,tc_,ts_,lc_,ht_,e_)

# lesson 8: the supermarket
_s=('#efc69e','#5a3a28','side','#f4f6f8','shirt','#2f3a55',1.05)
K['Sam']=_s+('uApron ap=#2f8f5b mous sh=#f4f1ea',)          # tomatoes and cheese
K['SamF']=_s+('uApron ap=#2f6fa8 hChef mous sh=#f4f1ea',)    # fish
K['SamB']=_s+('uApron ap=#c86a9a hFlower mous sh=#f4f1ea',)  # flowers
K['SamT']=_s[:3]+('#c8453c','shirt','#2f3a55',1.05,'uBow mous sh=#f4f1ea')  # till
K['Ruth']=('#8a5636','#cfcac6','curly','#5b4a8c','blazer','#3a3358',.96,'old uScarf sc=#e8752a glasses sh=#5a2f3a')
K['GraceD']=K['Grace'][:3]+('#d9604a','dress','#a8452a',.99,'')
K['ArminD']=K['Armin'][:7]+('uBand',)
for n_,v_ in dict(Cu1=('#f3ccb2','#b9b4b0','short','#3f7fb8','sweater','#3a3a48',1.07,'beard sh=#6b4a34'),Cu2=('#e2ad84','#2b1d18','pony','#2f9a7a','tee','#46506e',.97,'sh=#f4f1ea'),Cu3=('#f5d2b2','#1f1a22','bob','#e0a23c','hoodie','#2f3a55',.94,'glasses'),Cu4=('#7a4a30','#1b1312','curlys','#6b5aa8','shirt','#30343f',1.09,'glasses'),Baby=('#eab98f','#4a2c20','tousle','#ffd84d','tee','#ffffff',.55,'')).items(): K[n_]=v_
K['ArminAp']=K['Armin'][:7]+('uBand uApron ap=#2f8f5b',)
POSES['hair']=((66,-572),(-86,-198))

# special story S01: the duck pyjamas
YD='#ffcf3f'
K['Ben']=('#f0c3a0','#6b3f26','side','#262d3d','blazer',YD,1.06,'uTie pat=duck sh=#d9604a')
K['BenT']=K['Ben'][:5]+('#22262f',1.06,'uTie')
K['Kate']=('#f3c9ac','#a8452a','bun','#2f8f6b','sweater','#3a4a70',.98,'')
K['Nina']=('#f3c9ac','#8a4b2c','pony','#7d5fc0','tee','#4a6fa5',.84,'')
K['Stone']=('#8a5636','#1b1312','bob','#a8325a','blazer','#a8d0ea',.98,'glasses')
K['StoneP']=K['Stone'][:3]+('#a8d0ea','shirt','#a8d0ea',.98,'glasses pj pat=moon pc=#fff6d0 pg=#a8d0ea sh=#ffffff')
K['ArminSk']=K['Armin'][:7]+('uSkirt',)
for n_,sk_,hc_,hs_,cl_,p_,pc_,ht_,e_ in (('Pj1','#f6cfb4','#d9b25a','short','#d9604a','dot','#ffffff',1.05,'beard'),('Pj2','#e2ad84','#2b1d18','long','#8a6fd0','star','#ffd84d',.97,''),('Pj3','#c48a5e','#1f1715','side','#4fa57d','dot','#eaf6d0',1.03,'glasses'),('Pj4','#f5d2b2','#1f1a22','bob','#f29bb2','heart','#c8324e',.94,''),('Pj5','#7a4a30','#1b1312','curlys','#3f7fb8','star','#ffffff',1.08,''),('Pj6','#f0c9ae','#c9c4bd','bun','#f0a94a','dot','#ffffff',.95,'old')): K[n_]=(sk_,hc_,hs_,cl_,'shirt',cl_,ht_,f'{e_} pj pat={p_} pc={pc_} sh=#ffffff')
K['BenH']=K['Ben'][:7]+('uTie half pat=duck sh=#d9604a',)
POSES['lap']=((96,-268),(-96,-268))
POSES['give2']=((150,-330),(-120,-230))
POSES['hold2']=((62,-292),(-62,-292))
