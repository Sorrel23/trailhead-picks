---
layout: home
title: Latest picks
---
## Winter hiking gear guides

Heading out in snow and ice? Start with these researched buying guides for traction, gaiters, warm hands and feet, and cold-proof gear.

{% assign winter = site.posts | where_exp: "p", "p.tags contains 'winter hiking'" %}
<ul>
{%- for p in winter limit: 8 %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
{%- endfor %}
</ul>
