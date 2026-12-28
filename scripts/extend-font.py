"""Adds ǎ, ǧ and ħ to Poppins (SIL Open Font License) from its own parts: the caron of ň and the bar of đ.
The result has a name of its own, "Hewrami Poppins"."""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
def contours(f,ch):
    gs=f.getGlyphSet();p=DecomposingRecordingPen(gs);gs[f.getBestCmap()[ord(ch)]].draw(p);r=[];c=[]
    for op in p.value:
        c.append(op)
        if op[0] in('closePath','endPath'): r.append(c);c=[]
    return r
def box(cs):
    b=BoundsPen(None)
    for c in cs:
        for o,a in c: getattr(b,o)(*a)
    return b.bounds
move=lambda cs,dx,dy=0,sx=1,x0=0:[[(o,tuple((round(x0+(x-x0)*sx+dx),round(y+dy)) for x,y in a)) for o,a in c] for c in cs]
for w in(400,500,600,700):
    A=TTFont(f'{src}/poppins-latin-{w}-normal.woff2');X=TTFont(f'{src}/poppins-latin-ext-{w}-normal.woff2')
    n,nc=contours(A,'n'),contours(X,'ň');xh=box(n)[3]
    caron=[c for c in nc if box([c])[1]>xh*.98]
    nb=box(n);cb=box(caron);mid=(cb[0]+cb[2])/2
    print(w,'ň',len(nc),'caron',len(caron),cb,'đ',[box([c]) for c in contours(X,'đ')],'h',[box([c]) for c in contours(A,'h')],'xh',xh)
    d=contours(A,'d');dc=contours(X,'đ')
    new={}
    for base,ch in(('a','ǎ'),('g','ǧ')):
        cs=contours(A,base);b=box([max(cs,key=lambda c:(box([c])[2]-box([c])[0]))]);new[ch]=(cs+move(caron,(b[0]+b[2])/2-mid),A['hmtx'][A.getBestCmap()[ord(base)]][0])
    h=contours(A,'h');hb=box(h);db=box(d)
    # height and thickness of the bar of đ, laid across the stem of h
    pts=sorted({round(y) for c in dc for o,a in c for x,y in a if x>db[2]+5});y0,y1=pts[0],pts[-1]
    over=max(x for c in dc for o,a in c for x,y in a)-db[2]
    left=min(x for c in dc for o,a in c for x,y in a if y0-3<=y<=y1+3 )
    stem=[x for o,a in h[0] for x,y in a if y>hb[3]-3];s0,s1=min(stem),max(stem);reach=(db[2]-(s1-s0))-left
    bar=[('moveTo',((round(s0-over),y0),)),('lineTo',((round(s0-over),y1),)),('lineTo',((round(s1+reach),y1),)),('lineTo',((round(s1+reach),y0),)),('closePath',())]
    new['ħ']=(h+[bar],A['hmtx'][A.getBestCmap()[ord('h')]][0]);print('  bar',y0,y1,'over',over,'reach',reach)
    order=X.getGlyphOrder()
    for ch,(cs,adv) in new.items():
        g='uni%04X'%ord(ch);p=TTGlyphPen(None)
        for c in cs:
            for o,a in c: getattr(p,o)(*a)
        gl=p.glyph();order=X.getGlyphOrder()
        X['glyf'][g]=gl;gl.recalcBounds(X['glyf']);X['hmtx'][g]=(adv,gl.xMin)
        for t in X['cmap'].tables:
            if t.isUnicode(): t.cmap[ord(ch)]=g
    if 'GDEF' in X: del X['GDEF']
    for f,k in((A,'latin'),(X,'latin-ext')):
        for r in f['name'].names:
            if r.nameID in(1,3,4,6,16): f['name'].setName(r.toUnicode().replace('Poppins','HewramiPoppins' if r.nameID==6 else 'Hewrami Poppins'),r.nameID,r.platformID,r.platEncID,r.langID)
        f.flavor='woff2';f.save(f'{out}/hewrami-poppins-{k}-{w}.woff2')
