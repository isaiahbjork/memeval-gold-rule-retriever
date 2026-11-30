import glob,json,re
from difflib import*
c,=glob.glob('/input/*')
(_,y),(_,x)=sorted(json.load(open(c)).items())
many=lambda o:re.findall(r'([^\W_]{1,3}[^\W_]*?)s?(?![^\W_])',o.lower())
may=many(x['query'])
g={*may}-{*many(str(y))}
yours={line for line in may if len(line)>2}-{*many('''the a an and or but if then else when while because so as than that this these those there here where which who
whom whose what why how all any each every both either neither some many much more most few less least no not none
nothing something anything everything someone anyone everyone nobody one two three four five six seven eight nine ten
first second third last next other another same such own only just also too very quite rather almost already still
yet again ever never always often usually sometimes once twice instead otherwise however therefore thus hence although
though unless until since before after during within without about above below under over between among through
across along around against toward towards into onto upon from with by for of in on at to up down out off near far
I you he she it we they me him her us them my your his its our their mine yours hers ours theirs myself yourself
himself herself itself ourselves themselves is are was were be been being am have has had having do does did done
doing will would shall should can could may might must need ought let lets''')}
y=[own for own in y if own['owner']==x['user']]
f={own['id']:own for own in y}
for own in y:own|=own['attributes'];own[0]=0,0;own[1]=own.get('scope')==None or{*own['scope']}&{*x['scope']}-{'user:universal'};own[2]=own[1]and not(own.get('epistemic_status')in('superseded','archived')or own.get('superseded_by')or own.get('resolved_at'));own[3]=own[2]and own.get('type')!='open_question'and not own.get('pinned')
for own in y:
 row=[many(value)for value in(own.get('aliases')or[])+[own.get('canonical_name')or'']]
 rows=yours&{*sum(row,[])}
 t=10*(any(value and all(line in may or get_close_matches(line,g,1,.88)for line in value)for value in row)if any(row)else'number'not in may or any(re.findall(r'\d',own['content'])))+3*len(rows)
 n=own
 for _ in y:n=f.get(n.get('superseded_by'),n)
 n[0]=max(n[0],(t+3*len({line for line in yours&{*many(own['content'])}if len(line)>4}-rows),t))
your=sorted([own for own in y if own[3]],key=lambda own:-own[0][0])
json.dump([own['id']for own in your][:10][:max(0,x['budget'].get('maxBeliefs',99)-sum(1 for own in y if own[2]and own.get('pinned')))]*(may>[]and any(5*own[0][0]>=3*max([an[0][0]for an in y if not an[3]and(not own[0][1]or an[1])]+[1])for own in your)),open('/output'+c[6:-2]+'out','w'))