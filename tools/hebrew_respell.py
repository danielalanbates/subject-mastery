# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Generate voice respellings for Biblical Hebrew transliterations (docs/VOICE.md, Biblical Hebrew).
Usage: python3 tools/hebrew_respell.py word [word...]  -> prints word -> respelling.
Read every output over by hand before adding it to BIBLICAL_HEBREW_WORDS in pipeline/tts.py."""
import re
DIG=['ch','kh','sh','ts']
V=set('aeiou')
def toks(w):
    w=w.lower(); t=[]; i=0
    while i<len(w):
        if w[i:i+2] in DIG: t.append(w[i:i+2]); i+=2; continue
        t.append(w[i]); i+=1
    # collapse doubled consonants (modern Israeli does not double)
    o=[]
    for x in t:
        if o and x==o[-1] and x not in V: continue
        o.append(x)
    # y after a vowel and not before a vowel is a diphthong glide: mark
    r=[]
    for k,x in enumerate(o):
        if x=='y' and k>0 and o[k-1] in V and (k+1==len(o) or o[k+1] not in V):
            r[-1]=r[-1]+'y'   # ay, ey, oy, uy
        else: r.append(x)
    return r
def isv(x): return x[0] in V
DIPH_A={'':'eye','h':'high','v':'vie','b':'buy','kh':'khye','l':'lie','m':'my','n':'nigh','s':'sigh','sh':'shy','t':'tie','d':'dye','r':'rye','p':'pie','k':'kye','g':'guy','z':'zye'}
def gen(w):
    t=toks(w)
    nuc=[i for i,x in enumerate(t) if isv(x)]
    if not nuc: return None
    sylls=[]; start=0
    for j,n in enumerate(nuc):
        if j+1<len(nuc):
            nxt=nuc[j+1]; cl=nxt-n-1
            cut=n+1 if cl<=1 else nxt-1 if cl==2 else n+2
            sylls.append(t[start:cut]); start=cut
        else: sylls.append(t[start:])
    out=[]
    for k,s in enumerate(sylls):
        vi=[i for i,x in enumerate(s) if isv(x)][0]
        on=s[:vi]; v=s[vi]; co=s[vi+1:]
        last=k==len(sylls)-1
        if last and co==['h']: co=[]
        def C(c): return {'ch':'kh','q':'k','w':'v'}.get(c,c)
        O=''.join(C(c) for c in on)
        if O.endswith('g') and v[0] in 'ei': O+='h'
        Co=''.join(C(c) for c in co)
        if v=='ay':
            syl=DIPH_A.get(O,O+'eye') if not co else O+'eye'+Co
        elif v=='ey': syl=O+'ay'+Co
        elif v=='oy': syl=O+'oy'+Co
        elif v=='uy': syl=O+'ooey'+Co
        else:
            if co: vv={'a':'ah','e':'e','i':'ee','o':'oh','u':'oo'}[v]
            else: vv={'a':'ah','e':'eh','i':'ee','o':'oh','u':'oo'}[v]
            syl=O+vv+Co
        out.append(syl)
    return ' '.join(out)
if __name__=='__main__':
    import sys
    for w in sys.argv[1:]: print(w,'->',gen(w))
