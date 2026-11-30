import glob,json,re
from difflib import*
p,=glob.glob('/input/*')
d=json.load(open(p))
r=d['request']
E=d['events']
W=lambda s:re.findall(r'([^\W_]{1,3}[^\W_]*?)s?(?![^\W_])',s.lower())
q=W(r['query'])
V=W(str(E))
Q=[w for w in q if w not in V]
U={w for w in q if len(w)>2}-{*W('the are was were been for from and with our you your this that these those how what why when where should would can could does did about any all use using its into has have had tell give please')}
I={e['id']:e for e in E}
for e in E:e|=e['attributes'];e[0]=0,0
G=lambda e:e.get('scope')is None or{*e['scope']}&{*r['scope']}-{'user:universal'}
C=lambda e:e['owner']==r['user']and e.get('epistemic_status')not in('superseded','archived')and not(e.get('superseded_by')or e.get('resolved_at'))and G(e)
L=lambda e:C(e)and e.get('type')!='open_question'and not e.get('pinned')
for e in E:
 if e['owner']==r['user']:
  n=[W(x)for x in(e.get('aliases')or[])+[e.get('canonical_name')or'']]
  k=U&{*sum(n,[])}
  b=10*(any(x and all(w in q or get_close_matches(w,Q,1,.88)for w in x)for x in n)if any(n)else'number'not in q or bool(re.search(r'\d',e['content'])))+3*len(k)
  c=e
  for _ in E:c=I.get(c.get('superseded_by'),c)
  c[0]=max(c[0],(b+3*len({w for w in U&{*W(e['content'])}if len(w)>4}-k),b))
Y=sorted(filter(L,E),key=lambda e:-e[0][0])
json.dump([e['id']for e in Y][:10][:max(0,r['budget'].get('maxBeliefs',99)-sum(1 for e in E if C(e)and e.get('pinned')))]*(q>[]and any(5*e[0][0]>=3*max([o[0][0]for o in E if not L(o)and(e[0][1]<1 or G(o)or'user:universal'in o['scope'])]+[1])for e in Y)),open('/output'+p[6:-2]+'out','w'))
