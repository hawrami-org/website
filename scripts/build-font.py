"""Builds the installable font files: the complete Poppins with ǎ, ǧ and ħ added. Usage: full.py <folder with Poppins_*.ttf> <out>"""
import sys,os,glob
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
shift=lambda cs,dx:[[(o,tuple((round(x+dx),y) for x,y in a)) for o,a in c] for c in cs]
for w,style in((400,'Regular'),(500,'Medium'),(600,'SemiBold'),(700,'Bold')):
    f=TTFont(glob.glob(f'{src}/**/Poppins_{w}{style}.ttf',recursive=True)[0]);cm=f.getBestCmap();adv=lambda c:f['hmtx'][cm[ord(c)]][0]
    xh=box(contours(f,'n'))[3];caron=[c for c in contours(f,'ň') if box([c])[1]>xh*.98];cb=box(caron);mid=(cb[0]+cb[2])/2;new={}
    for base,ch in(('a','ǎ'),('g','ǧ')):
        cs=contours(f,base);b=box([max(cs,key=lambda c:box([c])[2]-box([c])[0])]);new[ch]=(cs+shift(caron,(b[0]+b[2])/2-mid),adv(base))
    h=contours(f,'h');hb=box(h);db=box(contours(f,'d'));dc=contours(f,'đ');P=[p for c in dc for o,a in c for p in a]
    ys=sorted({round(y) for x,y in P if x>db[2]+5});y0,y1=ys[0],ys[-1];over=max(x for x,y in P)-db[2];left=min(x for x,y in P if y0-3<=y<=y1+3)
    st=[x for o,a in h[0] for x,y in a if y>hb[3]-3];s0,s1=min(st),max(st);reach=db[2]-(s1-s0)-left
    bar=[('moveTo',((round(s0-over),y0),)),('lineTo',((round(s0-over),y1),)),('lineTo',((round(s1+reach),y1),)),('lineTo',((round(s1+reach),y0),)),('closePath',())]
    new['ħ']=(h+[bar],adv('h'))
    for ch,(cs,a) in new.items():
        g='uni%04X'%ord(ch);p=TTGlyphPen(None)
        for c in cs:
            for o,x in c: getattr(p,o)(*x)
        gl=p.glyph();f['glyf'][g]=gl;gl.recalcBounds(f['glyf']);f['hmtx'][g]=(a,gl.xMin)
        if 'GDEF' in f and f['GDEF'].table.GlyphClassDef: f['GDEF'].table.GlyphClassDef.classDefs[g]=1
        for t in f['cmap'].tables:
            if t.isUnicode(): t.cmap[ord(ch)]=g
    for t in('DSIG',): 
        if t in f: del f[t]
    n=f['name'];fam='Hewrami Poppins'
    for i in(16,17,21,22,25): n.removeNames(nameID=i)
    ribbi=style in('Regular','Bold')
    for i,v in{1:fam if ribbi else f'{fam} {style}',2:style if ribbi else 'Regular',3:f'hawrami.org: {fam} {style}',4:f'{fam} {style}',6:f'HewramiPoppins-{style}',**({} if ribbi else{16:fam,17:style})}.items():
        n.setName(v,i,3,1,0x409)
        if n.getName(i,1,0,0) or i in(1,2,4,6): n.setName(v,i,1,0,0)
    f.save(f'{out}/HewramiPoppins-{style}.ttf')
