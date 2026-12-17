---
title: Projects
permalink: /projects/
---
{% assign projects = site.projects | sort: 'order' %}
{% for project in projects %}
## {{ project.title }}

{{ project.question }} {{ project.objective | downcase | prepend: "I aim to " }}
{% for id in project.papers %}{% assign paper = site.data.publications | where: 'id', id | first %}
{% if paper %}- [{{ paper.title }}](/publications/#{{ id }})
{% endif %}{% endfor %}
{% endfor %}

## Research software

{% for s in site.data.software %}
- **{{ s.name }}** — {{ s.description }} {% for link in s.links %}[{{ link[0] }}]({{ link[1] }}) {% endfor %}
{% endfor %}
