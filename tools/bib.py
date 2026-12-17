"""Run with Python 3 and PyYAML after editing publication data."""
from pathlib import Path
import yaml,re
root=Path(__file__).resolve().parents[1]
seen=set()
for p in yaml.safe_load((root/'_data/publications.yml').read_text()):
    keys={p['doi'].lower(),re.sub(r'\W','',p['title'].lower()),p['id']}
    if seen & keys or p['authors'].count('Gazi Akgün')!=1:
        raise ValueError(p['id'])
    seen.update(keys)
    kind={'Conference Papers':'inproceedings','Journal Papers':'article','Book Chapters':'incollection'}.get(p['category'],'misc')
    fields={'title':'{'+p['title']+'}','author':' and '.join(p['authors']),
            'journal' if kind=='article' else 'booktitle':p['venue'],'year':p['year'],'doi':p['doi']}
    for key,name in [('volume','volume'),('issue','number'),('page','pages')]:
        if key in p: fields[name]=p[key]
    body=',\n'.join('  '+k+' = {'+re.sub(r'([&%_#])',r'\\\1',str(v))+'}' for k,v in fields.items())
    (root/'bib'/(p['id']+'.bib')).write_text('@'+kind+'{'+p['id']+',\n'+body+'\n}\n')
