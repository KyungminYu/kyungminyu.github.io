---
layout: page
title: Concepts
permalink: /concepts/
---

{% assign concepts = site.concepts | sort: "title" %}
{% if concepts.size > 0 %}
<ul class="post-list concept-list">
  {% for concept in concepts %}
    <li>
      <h3><a class="post-link" href="{{ concept.url | relative_url }}">{{ concept.title | escape }}</a></h3>
    </li>
  {% endfor %}
</ul>
{% else %}
No concepts published yet.
{% endif %}
