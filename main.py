from difflib import*
from glob import*
from json import*
from re import*
c,=glob('/input/*')
y,x=load(open(c)).values()
many=lambda o:findall(r'([a-z\d]+?)s?(?![a-z\d])',o.lower())
may=many(x['query'])
g={*may}-{*many(str(y))}
f={line for line in may if line[2:]}-{*many('''the with''')}
y=[own|own['attributes']for own in y if own['owner']==x['user']]
for own in y:own[0]=0;own[1]={*own.get('scope',[0])}&{*x['scope'],0};own[3]=own[1]and(('archived'in own.values()or'open_question'in own.values()or own.get('pinned'))and 3or 5)or 1
for own in y:
 row=[many(value)for value in[*own.get('aliases',''),own.get('canonical_name','')]]
 n=own
 for an in y:n=[n,an][an['id']==n.get('superseded_by')]
 n[0]=max(n[0],3*(any(all(line in may or get_close_matches(line,g,1,.88)for line in value)for value in row)if own['attributes']else'number'not in may or any(findall(r'\d',own['content'])))+len(f&{*sum(row,[])})+len({line for line in f&{*many(own['content'])}if line[4:]}))
y.sort(key=lambda own:-own[0]*own[3])
dump([own['id']for own in y if own[3]>4][:10]*(min(x['budget'].values())>sum(1 for own in y if own[1]and own.get('pinned'))and any(own[3]>4<5*own[0]for own in y[:1])),open('/output'+c[6:-2]+'out','w'))