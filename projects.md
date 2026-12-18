---
title: Projects
permalink: /projects/
---
{% assign projects = site.projects | sort: 'order' %}
{% for project in projects %}
## {{ project.title }}

{{ project.question }} {{ project.objective | downcase | prepend: "I aim to " }}
{% if project.title == 'Autonomous Vehicle Research Platform' %}

<div style="width:100%;max-width:760px;margin:1rem 0;">
  <iframe src="https://www.youtube-nocookie.com/embed/TpCRHCqmPp4" title="Autonomous Vehicle Research Platform video" width="560" height="315" style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0;" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
  <p><a href="https://www.youtube.com/watch?v=TpCRHCqmPp4" target="_blank" rel="noopener noreferrer">Watch on YouTube</a></p>
</div>

{% elsif project.title == 'Emergency Vehicle Coordination' %}

<div style="width:100%;max-width:760px;margin:1rem 0;">
  <iframe src="https://drive.google.com/file/d/1GQztsXNM8kzBBjP-qJH7FErVN_WT1KBk/preview" title="Emergency Vehicle Coordination video" width="560" height="315" style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0;" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
  <p><a href="https://drive.google.com/file/d/1GQztsXNM8kzBBjP-qJH7FErVN_WT1KBk/view" target="_blank" rel="noopener noreferrer">Watch on Google Drive</a></p>
</div>

{% endif %}
{% for id in project.papers %}{% assign paper = site.data.publications | where: 'id', id | first %}
{% if paper %}- [{{ paper.title }}](/publications/#{{ id }})
{% endif %}{% endfor %}
{% endfor %}

## Research software

{% for s in site.data.software %}
- **{{ s.name }}** — {{ s.description }} {% for link in s.links %}[{{ link[0] }}]({{ link[1] }}) {% endfor %}
{% endfor %}
