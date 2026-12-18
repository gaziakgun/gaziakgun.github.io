---
title: Publications
permalink: /publications/
---
You can also find my papers on [Google Scholar]({{ site.data.profile.links['Google Scholar'] | escape }}) and [ORCID]({{ site.data.profile.links.ORCID }}).

{% assign categories = 'Preprints / Submitted|Journal Papers|Conference Papers|Book Chapters|Patents and Registered Designs' | split: '|' %}
{% assign resources = 'Paper DOI PDF Code Video Dataset Patent Registry BibTeX' | split: ' ' %}
{% for category in categories %}
{% assign papers = site.data.publications | where: 'category', category | sort: 'date' | reverse %}
{% if papers.size > 0 %}
<h2>{{ category }}</h2>
<ol class="papers">
{% for p in papers %}
<li id="{{ p.id }}">
{% for name in p.authors %}{% if name == site.title %}<b>{{ name }}</b>{% else %}{{ name | escape }}{% endif %}, {% endfor %}
“{{ p.title | escape }},” <i>{{ p.venue | escape }}</i>{% if p.patent_number %}, {{ p.patent_type | escape }} {{ p.patent_number | escape }}{% endif %}{% if p.volume %}, {{ p.volume }}{% if p.issue %}({{ p.issue }}){% endif %}{% endif %}{% if p.page %}, {{ p.page | replace: '-', '–' }}{% endif %}, {{ p.year }}.
<span class="resources">
{% for label in resources %}{% assign url = p[label] %}
{% if label == 'DOI' and p.doi %}{% assign url = p.doi | prepend: 'https://doi.org/' %}{% elsif label == 'BibTeX' %}{% assign url = p.id | prepend: '/bib/' | append: '.bib' %}{% endif %}
{% if url and url != empty %}<a href="{{ url | escape }}">{{ label }}</a>{% endif %}{% endfor %}
</span></li>
{% endfor %}
</ol>
{% endif %}
{% endfor %}
