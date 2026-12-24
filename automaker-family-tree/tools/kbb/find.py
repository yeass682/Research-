import glob,re,urllib.parse
P='/tmp/claude-0/s/476234644542/scratchpad/v225/pages/en.wikipedia.org_wiki_'
A={}
for f in glob.glob(P+'*.txt'):
    A.setdefault(re.sub('[^a-z0-9]','',f[len(P):-4].lower()),[]).append(f)
def files(title):
    """all saved files for a Wikipedia title, percent-encoded or not"""
    d=urllib.parse.unquote(title);ks=set()
    for t in (title,d,re.sub(r'[^\x00-\x7f]','',d),''.join(c if ord(c)<128 else '_' for c in d)): ks.add(re.sub('[^a-z0-9]','',t.lower()))
    return sorted({f for k in ks for f in A.get(k,[])},key=lambda f:-len(open(f,encoding='utf8').read()))
