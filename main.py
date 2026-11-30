import glob,json,re
from difflib import*
p,=glob.glob('/input/*')
d=json.load(open(p))
r=d['request']
E=d['events']
W=lambda s:re.findall(r'[^\W_]+',s.lower())
q=W(r['query'])
I={e['id']:e for e in E}
o={}
P=0
B=lambda e,a:e['owner']==r['user']and a.get('epistemic_status')not in('superseded','archived')and not a.get('superseded_by')and not a.get('resolved_at')and(a.get('scope')is None or{*a['scope']}&{*r['scope']})
for e in E:
 a=e['attributes']
 m=any(all(get_close_matches(w,q,1,.88)for w in W(n))for n in a.get('aliases',[])+[a.get('canonical_name','')])and(a or'number'not in q or re.search(r'\d',e['content']))
 P+=bool(B(e,a)and a.get('pinned'))
 for _ in E:
  if a.get('superseded_by'):e=I[a['superseded_by']];a=e['attributes']
 if q and m and B(e,a)and a.get('type')!='open_question'and not a.get('pinned')and'user:universal'not in a.get('scope',[]):o[e['id']]=1
json.dump([*o][:max(0,min(10,r['budget'].get('maxBeliefs',99)-P))],open('/output'+p[6:-2]+'out','w'))
