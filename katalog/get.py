import json,time,subprocess,sys,os,re
A=[]
for l in open('artists.txt'):
    h,x=l.strip().split('|');k,g=h.split()
    A+=[(n,k,g) for n in x.split(';')]
base=json.load(open('../hit/songs.json'));known={n.lower() for n,_,_ in A}
A+=[(s['a'].split(' & ')[0],s['k'],s['l']) for s in base if s['a'].split(' & ')[0].lower() not in known]
seen=set();A=[a for a in A if not(a[0].lower() in seen or seen.add(a[0].lower()))]
json.dump(A,open('A.json','w'))
def get(url,args):
    c=['curl','-s','-m','25','-G',url,'-w','\n%{http_code}']
    for a,b in args.items():c+=['--data-urlencode',f'{a}={b}']
    o=subprocess.run(c,capture_output=True,text=True).stdout;b,_,s=o.rpartition('\n');return s,b
which=sys.argv[1];os.makedirs(which,exist_ok=True)
W=int(sys.argv[2]) if len(sys.argv)>2 else 0;M=int(sys.argv[3]) if len(sys.argv)>3 else 1
for i,(n,k,g) in enumerate(A):
    if i%M!=W:continue
    f=f'{which}/{i}.json'
    if os.path.exists(f):continue
    if which=='it':
        for t in range(30):
            s,b=get('https://itunes.apple.com/search',dict(term=n,media='music',entity='song',attribute='artistTerm',country='DE',limit=200))
            if s=='200':open(f,'w').write(b);break
            time.sleep(1)
        else:print('fail',n,s,flush=True)
        time.sleep(1)
    else:
        try:
            r=json.loads(get('https://api.deezer.com/search/artist',dict(q=n,limit=5))[1])['data']
            nn=lambda s:re.sub(r'\W','',s.lower());r=sorted(r,key=lambda x:(nn(x['name'])!=nn(n),-x['nb_fan']))[0]
            open(f,'w').write(get(f"https://api.deezer.com/artist/{r['id']}/top",dict(limit=25))[1])
        except Exception as e:print('fail',n,e,flush=True)
        time.sleep(.25)
print('fertig',len(A))
