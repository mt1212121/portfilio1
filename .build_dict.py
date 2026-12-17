import json,difflib,re
exec(open('/tmp/en1.py').read()); exec(open('/tmp/en2.py').read()); exec(open('/tmp/en3.py').read())
raw={}
for d in (EN, EN2, EN3): raw.update(d)
lst=[l.rstrip('\n') for l in open('/tmp/ar_strings.txt',encoding='utf-8') if l.strip()]
pool=set(lst)
fixed={}; misses=[]
for k,v in raw.items():
    kk=k.strip()
    if kk in pool: fixed[kk]=v; continue
    cand=difflib.get_close_matches(kk,lst,n=1,cutoff=0.86)
    if cand: fixed[cand[0]]=v
    else: misses.append(kk)
covered=[x for x in lst if x in fixed]
print('dict entries:',len(raw),'| matched:',len(fixed),'| uncovered strings:',len(lst)-len(covered))
print('--- uncovered (first 60):')
for x in lst:
    if x not in fixed: print(' *',x[:90])
json.dump(fixed,open('/tmp/en_dict.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
