---
layout: page
title: Blog
kicker: Technical Writing
subtitle: Essays and notes on software engineering, distributed systems, and applied AI.
permalink: /blog/
---

{% if site.posts.size > 0 %}
<ul class="post-list">
  {% for post in site.posts %}
    <li>
      <span class="post-meta">{{ post.date | date: "%B %-d, %Y" }}</span>
      <h3><a class="post-link" href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
      {% if post.excerpt %}{{ post.excerpt }}{% endif %}
    </li>
  {% endfor %}
</ul>
{% else %}
<p>No posts yet. In the meantime, feel free to explore the <a href="{{ '/concepts/' | relative_url }}">engineering concept notes</a> or <a href="{{ '/portfolio/' | relative_url }}">selected projects</a>.</p>
{% endif %}
