from pathlib import Path
import json,re,datetime
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
read=lambda k:json.loads((root/'data'/f'{k}.json').read_text(encoding='utf-8'))
p,e,a,s,l,m=map(read,['projects','events','actors','sources','library','meta'])
for name,rows in [('projects',p),('events',e),('actors',a),('sources',s),('library',l)]:
 ids=[x['id'] for x in rows];assert len(ids)==len(set(ids)),f'Doublons {name}'
P={x['id'] for x in p};S={x['id'] for x in s};assert {x['id'] for x in l}<=S
for x in s: assert urlparse(x['url']).scheme in ('http','https') or (not x['url'] and x.get('access')),x['id']
for x in p:
 assert x['status'] in m['status'] and x['facade'] in m['facades'] and x['technology'] in ['Posé','Flottant']
 assert x['opposition'] in ['documentee','signaux','non_documentee'];assert isinstance(x['mw'],(int,float)) and x['mw']>0
 assert -8.5<=x['lon']<=10 and 41<=x['lat']<=52
 assert x['sources'] and set(x['sources'])<=S;assert x['ao'] not in ('AO7','AO9') or not any(x['ao'] in y['history'] for y in p), 'Risque de double comptage historique'
 assert re.fullmatch(r'[a-z0-9-]+',x['id'])
for x in e:
 assert set(x['projects'])<=P and x['sources'] and set(x['sources'])<=S,x['id']
 assert x['dateKind'] in ['fait','collecte','prévision'] and x['scope'] in ['projet','façade','programme']
 assert re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?',x['date']),x['id']
 datetime.date.fromisoformat(x['date']+('-01-01' if len(x['date'])==4 else '-01' if len(x['date'])==7 else ''))
 if x['scope']=='projet':assert x['projects'],x['id']
for x in a:assert set(x['projects'])<=P and x['source'] in S,x['id']
for h in m['history']:assert set(h['sources'])<=S
print(f'OK : {len(p)} projets, {len(e)} événements, {len(a)} positions, {len(s)} sources.')
print('AO10 :',sum(x['mw'] for x in p if x['ao']=='AO10'),'MW ;',sum(x['ao']=='AO10' for x in p),'lots')
