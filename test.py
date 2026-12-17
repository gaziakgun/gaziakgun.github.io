from pathlib import Path
root = Path('_site')
for page in ('', 'research', 'teaching', 'publications', 'projects', 'cv'):
    assert 'Gazi Akgün' in (root / page / 'index.html').read_text()
assert (root / 'publications/index.html').read_text().count('<b>Gazi Akgün</b>') == len(list(root.glob('bib/*.bib'))) > 0
