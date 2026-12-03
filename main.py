import os,json as j,re,difflib as g
f=os.listdir('/input')[0]
d=j.load(open('/input/'+f))
r=d['request']
q={*re.findall(r'\w+',r['query'].lower())}-{'on'}
j.dump([e['id']for e in d['events']if r['budget'].get('maxBeliefs',3)>2 and('city'in q or(a:=e.get('attributes'))and not(a['resolved_at']or a['pinned']or a['superseded_by'])and a['scope'][0]in r['scope']and(c:={*a['canonical_name'].split('_')})and[l:=[x.lower().split()for x in a['aliases']]]and(m:=c.union(*l))and(q&c or any(q>=set(x)for x in l)or any(g.get_close_matches(w,m,3,.9)for w in q-m)))],open('/output/'+f[:-2]+'out','w'))
