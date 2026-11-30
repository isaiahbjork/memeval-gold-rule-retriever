import glob,json,re
from difflib import*
c,=glob.glob('/input/*')
j=json.load(open(c))
x=j['request']
y=j['events']
many=lambda on:re.findall(r'([^\W_]{1,3}[^\W_]*?)s?(?![^\W_])',on.lower())
an=many(x['query'])
source=many(str(y))
i=[lines for lines in an if lines not in source]
yours={lines for lines in an if len(lines)>2}-{*many('''the a an and or but if then else when while because so as than that this these those there here where which who
whom whose what why how all any each every both either neither some many much more most few less least no not none
nothing something anything everything someone anyone everyone nobody one two three four five six seven eight nine ten
first second third last next other another same such own only just also too very quite rather almost already still
yet again ever never always often usually sometimes once twice instead otherwise however therefore thus hence although
though unless until since before after during within without about above below under over between among through
across along around against toward towards into onto upon from with by for of in on at to up down out off near far
I you he she it we they me him her us them my your his its our their mine yours hers ours theirs myself yourself
himself herself itself ourselves themselves is are was were be been being am have has had having do does did done
doing will would shall should can could may might must need ought let lets''')}
f={own['id']:own for own in y}
for own in y:own|=own['attributes'];own[0]=0,0
most=lambda own:own.get('scope')==None or{*own['scope']}&{*x['scope']}-{'user:universal'}
every=lambda own:own['owner']==x['user']and own.get('epistemic_status')not in('superseded','archived')and not(own.get('superseded_by')or own.get('resolved_at'))and most(own)
dist=lambda own:every(own)and own.get('type')!='open_question'and not own.get('pinned')
for own in y:
 if own['owner']==x['user']:
  row=[many(value)for value in(own.get('aliases')or[])+[own.get('canonical_name')or'']]
  rows=yours&{*sum(row,[])}
  result=10*(any(value and all(lines in an or get_close_matches(lines,i,1,.88)for lines in value)for value in row)if any(row)else'number'not in an or any(re.findall(r'\d',own['content'])))+3*len(rows)
  n=own
  for _ in y:n=f.get(n.get('superseded_by'),n)
  n[0]=max(n[0],(result+3*len({lines for lines in yours&{*many(own['content'])}if len(lines)>4}-rows),result))
your=sorted(filter(dist,y),key=lambda own:-own[0][0])
json.dump([own['id']for own in your][:10][:max(0,x['budget'].get('maxBeliefs',99)-sum(1 for own in y if every(own)and own.get('pinned')))]*(an>[]and any(5*own[0][0]>=3*max([down[0][0]for down in y if not dist(down)and(own[0][1]<1 or most(down)or'user:universal'in down['scope'])]+[1])for own in your)),open('/output'+c[6:-2]+'out','w'))