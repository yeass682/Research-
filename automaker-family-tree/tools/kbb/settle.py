# v238: which "sources differ" notes the evidence closes, one decision per note
import json,re,sys
sys.path.insert(0,'.')
import ledger
O=ledger.out
def rng(s):
    r=[]
    for p in s.split():
        a,_,b=p.partition('-');r+=range(int(a),int(b or a)+1)
    return r
AG=rng('''22 34 43 53 65 66 67 78 83 89 90 98 100 101 102 106 107 111 112 126 129 134 136 141 145 158 159 169 170 173 174 175 176 185 187 200 206 210
216 220 221 223 226 231 233 241 251 254 295 298 308 312 317 318 319 324 325 327 329 332 333 341 352 357 358 359 360 362 364 366 370 373 377 379 380 383 384 386 391
414 420 426 430 435 438 439 440 445 491 493 494 495 507 513 520 522 523 525 526 527 528 529 530 533 534 535 536 555 556 558 565 567 571 572 573 581 584 586 594 595 596
600 603 604 607 608 609 610 614 615 625 629 630 631 632 635 636 637 641 642 643 656 657 658 662 664 670 703 565 593''')
MF=rng('0 23 117 119 124 125 127 148 151 152 153 167 195 219 240 256 320 330 331 335 337 363 374 419 436 437 492 509 518 519 524 578 582 583 585 644 180 202')
PS=rng('''63 93 182 183 211 244 245 247 248 249 257 259 260 261 262 297 299 342 343 345 346 347 395-413 434 446 447 449 473 474 475 476 477 478 480 481 483''')
EN=rng('104 105 118 171 230 243 263 309 348 375 382 416 417 418 504 505 293')
RD=rng('18 50 207 209 258 264 266 271 273 279 286 296 304 351 448 487 510 515 516 560 562 563 91 663 702')
MIN=rng('613 617 618 620 623 628 633 640 645 646 648 650 653 654 655 634 647 649 619')
NT=rng('''3 7 8 10 13 21 27 32 33 35 36 38 40 41 42 44 45 47 48 49 51 52 61 62 71 72 73 75 76 79 80 81 86 88 92 95 128 130 132 138 146 147 149 150 155 156 157 161 164 168 172 177 190 193 194 198
208 213 214 217 229 238 239 265 269 270 280 300 301 339 588 591 598 668 185 235 236 237 188 184 212 303 290 415 587 97 288 31 24 415 322''')
DROP=rng('2 4 59 181 621 659')
HN={'W':'Wikipedia','OD':'Over-Drive Magazine','MCC':'Muscle Car Club','CZ':'ConceptCarz','corvetteactioncenter.com':'Corvette Action Center','corvettestory.com':'CorvetteStory','s3.amazonaws.com':"the maker's media document",'auto-brochures.com':'the sales brochure','media.ford.com':'Ford','news.chevrolet.com':'Chevrolet','media.chevrolet.com':'Chevrolet','news.gm.com':'GM','cdn.dealereprocess.org':'the sales brochure','pictures.dealer.com':'the sales brochure','xr793.com':'the XR793 brochure archive','autobild':'','slashgear.com':'SlashGear','carwhere.com':'CarWhere','truecar.com':'TrueCar','dieselhub.com':'Diesel Hub','AutoData':'Auto-Data','theautochannel.com':'The Auto Channel','consumerguide.com':'Consumer Guide','ford.com':'Ford','autoblog.com':'Autoblog','oldcarsweekly.com':'Old Cars Weekly','stellantisfleet.com':"Ram's fleet guide",'dodge.com':'Dodge','topgear.com':'Top Gear','thedrive.com':'The Drive','ramtrucks.com':'Ram','pressroom.toyota.com':'Toyota','toyota.com':'Toyota','hondanews.com':'Honda','news.mazdausa.com':'Mazda','usa.nissannews.com':'Nissan','press.bmwgroup.com':'BMW','newsroom.bmwgroup.com':'BMW','pressroom.lexus.com':'Lexus','prnewswire.com':"the maker's press release",'static.nhtsa.gov':'a federal safety filing','newsroom.porsche.com':'Porsche','moparinsiders.com':'Mopar Insiders','miniusa.com':'MINI','steeda.com':'Steeda','mustangspecs.com':'MustangSpecs','clublexus.com':'Club Lexus','edmunds.com':'Edmunds','americanmuscle.com':'AmericanMuscle','motormatchup.com':'MotorMatchup','netcarshow.com':'NetCarShow','musclecarfacts.com':'Muscle Car Facts','lmr.com':'LMR','oocities.org':'an archived Mustang page','blueovaltrucks.com':'Blue Oval Trucks','drivingline.com':'DrivingLine','jdpower.com':'J.D. Power','motorologist.com':'Motorologist','pickuptrucktalk.com':'Pickup Truck Talk','kiamedia.com':'Kia','buildpriceoption.com':'BuildPriceOption','chevyhardcore.com':'Chevy Hardcore','camaros.org':'Camaros.org','uniquecarsandparts.com':'Unique Cars and Parts','horsepowermemories.com':'Horsepower Memories','autohistorypreservationsociety.org':'the Automotive History Preservation Society','news.gm.ca':'GM Canada','fordauthority.com':'Ford Authority','fordmuscle.com':'Ford Muscle','manualzilla.com':"the owner's manual",'s':''}
GOOD=('Wikipedia','KBB','OD','MCC','CZ','Carvana','Cars.com','AutoData')
def hosts(i):
    k,ev=O[i][1],O[i][3];h=float(k.split('|')[3]);tq=TQ[i];A,B=[],[]
    for (hp,t),H in ev.items():
        if hp==h and (t==tq or not tq):
            for x in H:
                if x.startswith('CZraw'): x='CZ'
                (B if x.endswith('~') else A).append(x.rstrip('~'))
    A=list(dict.fromkeys(A));B=[b for b in dict.fromkeys(B) if b not in A];return A,B
P=json.load(open('pwfull.json'));L=open('dlist.txt').read().split('\n')
TQ=[int(re.search(r' [\d.]+/(\d+) \[',l)[1]) if re.search(r' [\d.]+/(\d+) \[',l) else 0 for l in L[:len(O)]]
def nm(x): return HN.get(x) or HN.get({'Wikipedia':'W'}.get(x,x)) or x
def join(L): return L[0] if len(L)==1 else ', '.join(L[:-1])+' and '+L[-1]
def pick(X):
    pr=lambda x:(x in('MCC','CZ','Carvana'),x not in GOOD and x not in HN,x)
    return [nm(x) for x in sorted(X,key=pr) if x in GOOD or x in HN]
def clean(t):
    t=re.sub(r'^The figure shown is [^.]*?(?:lb-ft|hp)\. ','',t);return re.sub(r'^(DIFFER|Sources differ)[^:]*: ','',t)
S={};bad=[]
def cap(s): return s[0].upper()+s[1:]
MAKER=re.compile(r"maker|^(Ford|GM|Chevrolet|Toyota|Honda|Nissan|Hyundai|Kia|Mazda|BMW|MINI|Porsche|Audi|Volkswagen|Volvo|Subaru|Mitsubishi|Mercedes)$|newsroom|pressroom|hondanews|media\.|\.toyota\.|brochure|owner's manual|news\.")
def dissent(n,i):
    """the note quotes this source with other figures than the ones shown"""
    hp=int(O[i][1].split('|')[-1]);tq=TQ[i];al={'KBB':('KBB','Kelley Blue Book')}.get(n,(n.replace('the ','').replace("maker's ",''),))
    for q in re.split(r'(?<=[.;]) ',O[i][2]):
        if not any(x in q for x in al): continue
        # numbers that belong to another named source in the same sentence do not count
        k=min(q.find(x) for x in al if x in q);seg=q[k:]
        nh=[int(x.replace(',','')) for x in re.findall(r'(\d[\d,]*)(?:[ -]?hp| horsepower)',seg)];nt=[int(x.replace(',','')) for x in re.findall(r'(\d[\d,]*)[ -]lb-ft',seg)]
        if (nh and hp not in nh) or (nt and tq and tq not in nt): return True
    return False
def agree(i):
    A,B=hosts(i);a=[x for x in pick(A) if not dissent(x,i)];b=[x for x in pick(B) if not dissent(x,i) and x not in a][:2]
    if len(a)>=2: return join(a[:3])+' print this figure'
    if len(a)==1 and b: return a[0]+' prints this figure, and '+join(b)+(' prints' if len(b)==1 else ' print')+' it for the same engine in another model'
for i in sorted(set(AG)):
    r=agree(i)
    if r: S[i]=('S',cap(r)+'. '+clean(O[i][2]))
    else: bad.append((i,)+hosts(i))
MFX=[]
for i in MF:
    A,B=hosts(i);m=[x for x in A if MAKER.search(x) or MAKER.search(nm(x))]
    if m: S[i]=('S',"This is the maker's own published figure. "+clean(O[i][2]));MFX.append((i,O[i][1],m))
    else:
        r=agree(i)
        if r: S[i]=('S',cap(r)+'. '+clean(O[i][2]))
        else: bad.append((i,A,B))
for i in PS:
    hp=int(O[i][1].split('|')[-1]);nn=[int(x.replace(',','')) for x in re.findall(r'\d[\d,]*',O[i][2])]
    if not any(abs(x-hp*1.01387)<=1.6 and x>hp for x in nn): bad.append((i,'PS?',O[i][2][:160]));continue
    S[i]=('S','The gap matches the step from metric horsepower (PS) to US horsepower, so this looks like one rating in two units. The figure shown is US horsepower. '+clean(O[i][2]))
for i in EN: S[i]=('S','The figure shown is the whole hybrid system; the lower one covers only part of it. '+clean(O[i][2]))
for i in RD: S[i]=('S','The same rating, rounded or converted a little differently. '+clean(O[i][2]))
for i in MIN:
    hp=int(O[i][1].split('|')[-1]);tt=[int(x) for x in re.findall(r'(\d+) lb-ft',O[i][2])]
    hh=[int(x) for x in re.findall(r'(\d+) hp',O[i][2])]
    tt=list(dict.fromkeys(([TQ[i]] if TQ[i] else [])+tt))+[int(x) for x in re.findall(r'used here, lists (\d+)\.',O[i][2])]
    g=max(tt)-min(tt) if tt else 0
    if g and g<=0.021*max(tt) and all(h==hp for h in hh): S[i]=('N','The sources agree on horsepower. Their torque figures are %d lb-ft apart, or about %d%%. '%(g,max(1,round(100*g/max(tt))))+clean(O[i][2]))
    else: bad.append((i,'MIN?',O[i][2][:200]))
for i in NT: S.setdefault(i,('N',clean(O[i][2])))
for i in DROP: S[i]=('X','')
OVR={
 'ford:hy23|Escape|2005|133':('N',"The figure shown is the gasoline engine alone, as KBB's 2005 page prints it. KBB's 2008 page prints 155 hp, which looks like the engine and motor together."),
 'ford:hy25|Mariner|2009|155':('N',"KBB prints 171 hp and 171 lb-ft for the 2009 hybrid. Those are the figures of the regular 2.5L four, so the page looks like a copying slip."),
}
IDX={o[1]:i for i,o in enumerate(O)}
for k,v in OVR.items(): assert k in IDX,k;S[IDX[k]]=v
for k in ('toyota:2uz|Land Cruiser|2006|275','honda:j35|Odyssey|2005|255'): S.pop(IDX[k],None)
_k=[k for k in IDX if '|i8|2014|357' in k][0];S[IDX[_k]]=('S','The gap matches the step from metric horsepower (PS) to US horsepower, so this looks like one rating in two units. The figure shown is US horsepower. '+clean(O[IDX[_k]][2]))
_n=[k for k in IDX if '|Niro|2017|139' in k][0];S[IDX[_n]]=('N',clean(O[IDX[_n]][2]))
for i in list(S):
    t=S[i][1].replace('718 lb-ft in the batch, 717 at KBB','One source gives 718 lb-ft and KBB gives 717').replace("is universally quoted but not checked against a period source in this pass","is the one every source here quotes, but it has not been checked against a period document").replace('; it was not confirmed in this pass and real output was far higher','. It has not been checked against a period document, and real output was far higher').replace(' (verbatim)','').replace('used here, lists','the source shown, lists')
    S[i]=(S[i][0],t)
if __name__=='__main__':
    import collections
    print(collections.Counter(v[0] for v in S.values()),'left',712-len(S));print('not enough evidence:',*bad,sep='\n ')
    dup=[i for n,X in (('MF',MF),('PS',PS),('EN',EN),('RD',RD),('MIN',MIN)) for i in X if i in AG];print('overlap',dup)
    print('MF kept');[print(' ',*x) for x in MFX]
    json.dump({O[i][1]:v for i,v in S.items()},open('settled.json','w'),ensure_ascii=False,indent=0)
