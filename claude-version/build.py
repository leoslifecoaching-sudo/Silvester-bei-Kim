import json
R=json.load(open('songs1.json'))+json.load(open('songs.json'));fix={'Billie Jean':1982,'Schwarz zu Blau':2008}
G={'h':"U Can't Touch This|Ice Ice Baby|Die da!?!|Gangsta's Paradise|MfG|Lose Yourself|Hey Ya!|Yeah!|Easy|Roller|Komet|Haus am See|Schwarz zu Blau|Wildberry Lillet|Rapper's Delight|Sie ist weg|California Love|Jein|Men in Black|The Real Slim Shady|Schwule Mädchen|In da Club|Emanuela|Can't Hold Us|Was du Liebe nennst|HUMBLE.|God's Plan",
's':"Griechischer Wein|Ein Bett im Kornfeld|Mit 66 Jahren|Dschinghis Khan|Ein bißchen Frieden|Verdammt, ich lieb' dich|Anton aus Tirol|Ein Stern (... der deinen Namen trägt)|Atemlos durch die Nacht|Cordula Grün|Layla|Fürstenfeld|Marmor, Stein und Eisen bricht|Er hat ein knallrotes Gummiboot|Schöne Maid|Fiesta Mexicana|Er gehört zu mir|Aber bitte mit Sahne|Moskau|Ich war noch niemals in New York|Joana|Du hast mich tausendmal belogen|Viva Colonia|Johnny Däpp",
'd':"Stayin' Alive|Y.M.C.A.|Rasputin|I Will Survive|Cheri Cheri Lady|Rhythm Is a Dancer|What Is Love|Cotton Eye Joe|Macarena|Blue (Da Ba Dee)|Mambo No. 5|The Ketchup Song|Dragostea Din Tei|I Gotta Feeling|Sexy Bitch|Party Rock Anthem|Ai Se Eu Te Pego|Gangnam Style|Wake Me Up|Lean On|Jerusalema|Dance Monkey|September|Le Freak|The Rhythm of the Night|Freed from Desire|Samba de Janeiro|Sandstorm|One More Time|Levels|Titanium|Don't You Worry Child",
'r':"Hound Dog|Jailhouse Rock|Johnny B. Goode|(I Can't Get No) Satisfaction|My Generation|Paint It, Black|Brown Eyed Girl|Bad Moon Rising|Smoke on the Water|Knockin' on Heaven's Door|Sweet Home Alabama|Bohemian Rhapsody|Hotel California|We Will Rock You|Highway to Hell|Another Brick in the Wall, Part 2|Back in Black|Don't Stop Believin'|Skandal im Sperrbezirk|Eye of the Tiger|Africa|Every Breath You Take|Sonderzug nach Pankow|Jump|Summer of '69|1000 und 1 Nacht (Zoom!)|The Final Countdown|Livin' on a Prayer|Sweet Child O' Mine|Hier kommt Alex|Wind of Change|Smells Like Teen Spirit|Losing My Religion|Schrei nach Liebe|Wonderwall|Engel|Männer sind Schweine|It's My Life|Sonne|Ein Kompliment|Seven Nation Army|Perfekte Welle|Symphonie|Mr. Brightside|Durch den Monsun|'54, '74, '90, 2006|Viva la Vida|Irgendwas bleibt|Tage wie diese"}
gm={t:k for k,v in G.items() for t in v.split('|')}
miss=set(gm)-{r['t'] for r in R};assert not miss,miss
rep={'Bill Medley Jennifer':'Bill Medley & Jennifer','Ronson Bruno':'Ronson & Bruno','Gaga Bradley':'Gaga & Bradley','Lindenberg Apache':'Lindenberg & Apache','Ötzi Nik':'Ötzi & Nik','Robin Schürze':'Robin & Schürze','ROSÉ Bruno':'ROSÉ & Bruno'}
O=[]
for r in R:
    if r['t']=='Looking for Freedom':continue
    a=r['a']
    for x,y in rep.items():a=a.replace(x,y)
    O.append(dict(y=fix.get(r['t'],r['y']),t=r['t'],a=a,l=r['l'],k=gm.get(r['t'],'p'),v=r['v']))
O.sort(key=lambda r:r['y'])
import collections
s='[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in O)+']'
open('index.html','w').write(open('page.html').read().replace('/*DATA*/[]',s));print(len(O),collections.Counter(r['k'] for r in O),sum(not r['v'] for r in O))
