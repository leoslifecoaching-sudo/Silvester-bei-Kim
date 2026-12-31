import json,re,urllib.request as u,urllib.parse as p,unicodedata,concurrent.futures as c
def get(x):
    return u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'de'}),timeout=25).read().decode()
n=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower().replace('ß','ss')).encode('ascii','ignore').decode())
def job(l):
    f=l.strip().split('|')
    if f[-1]=='x':return
    y=int(f[4]) if len(f)>4 else int(f[0]); t,a=f[1],f[2]
    core=n(re.sub(r'\(.*?\)','',t) or t); bad=re.compile('karaoke|cover|live|remix|reaction|lyric|instrumental|tutorial|sped|slowed',re.I)
    best=None
    for k in range(3):
        try:
            h=get('https://www.youtube.com/results?search_query='+p.quote_plus(a+' '+t+' official'))
            ids=list(dict.fromkeys(re.findall(r'"videoRenderer":\{"videoId":"([^"]+)',h)))[:7];break
        except Exception as e: ids=[]
    c2=[]
    for r,i in enumerate(ids):
        try:o=json.loads(get('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i))
        except Exception:continue
        T=o['title'];A=o['author_name']; s=-r
        if core in n(T):s+=20
        if n(a.split()[-1]) in n(T+A):s+=10
        if bad.search(T) and not bad.search(t):s-=8
        c2.append((s,i,T,A))
    if c2:best=max(c2)
    return dict(y=y,t=t,a=a,l=f[3],v=best and best[1],s=best and best[0],T=best and best[2],A=best and best[3])
with c.ThreadPoolExecutor(8) as e:R=[r for r in e.map(job,open('songs.txt')) if r]
R.sort(key=lambda r:r['y']);json.dump(R,open('songs.json','w'),ensure_ascii=False)
for r in R:print(r['y'],r['t'][:28],'|',r['a'][:20],'|',r['s'],r['T'] and r['T'][:60],'|',r['A'])
