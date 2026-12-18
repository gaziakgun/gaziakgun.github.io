---
title: About me
---
I am a Research Assistant Professor at the [Center for Urban Informatics and Progress (CUIP)]({{ site.data.profile.links.CUIP }}) at the University of Tennessee at Chattanooga.

I study how robots adapt to people and their surroundings. In connected mobility, I’m interested in how vehicles use observations from roadside sensors when information arrives late. In rehabilitation robotics, I study how a device can assist movement as a person’s needs change.

## Research interests

- [Intelligent autonomous systems and cooperative perception](/research/#mobility)
- [Adaptive control and artificial intelligence](/research/#control)
- [Biomechatronics and rehabilitation robotics](/research/#robotics)

## Background

I received my Ph.D. in Mechatronics Engineering from Marmara University in 2019. I taught robotics and control at Marmara before joining UTC as a visiting assistant professor in 2024.

## Recent publications

{% assign recent = site.data.publications | where_exp: 'p', 'p.category != "Patents and Registered Designs"' | sort: 'date' | reverse %}
{% for p in recent limit:3 %}- [{{ p.title }}](/publications/#{{ p.id }}) · *{{ p.venue }}*, {{ p.year }}
{% endfor %}

[All publications](/publications/)
