---
layout: page
permalink: /software/
title: Research software
---
Public repositories for simulation and research. Consult the authors before considering any safety-critical use.

{% for s in site.data.software %}
## {{ s.name }}

{{ s.description }}

{% for l in s.links %}[{{ l[0] }}]({{ l[1] }}){% unless forloop.last %} · {% endunless %}{% endfor %}
{% endfor %}
