---
layout: page
title: Concepts
kicker: Engineering Reference
subtitle: Concise notes on algorithms, systems, distributed computing, and machine learning.
permalink: /concepts/
wide: true
---

{% assign concepts = site.concepts | sort: "title" %}
{% if concepts.size > 0 %}
<div class="concepts-toolbar">
  <span class="concepts-count" id="concepts-count">{{ concepts.size }} notes</span>
  <input
    type="search"
    id="concept-search"
    class="concept-search"
    placeholder="Filter concepts..."
    aria-label="Filter concepts"
  />
</div>

<ul class="concept-grid" id="concept-grid">
  {% for concept in concepts %}
    <li>
      <a class="concept-card" href="{{ concept.url | relative_url }}">
        <strong>{{ concept.title | escape }}</strong>
        <span>→</span>
      </a>
    </li>
  {% endfor %}
</ul>

<script>
  (function () {
    const input = document.getElementById("concept-search");
    const grid = document.getElementById("concept-grid");
    const count = document.getElementById("concepts-count");
    if (!input || !grid) return;

    const items = Array.from(grid.children);
    input.addEventListener("input", function () {
      const q = input.value.trim().toLowerCase();
      let visible = 0;
      items.forEach(function (li) {
        const match = !q || li.textContent.toLowerCase().includes(q);
        li.style.display = match ? "" : "none";
        if (match) visible += 1;
      });
      if (count) {
        count.textContent = q ? visible + " of " + items.length + " notes" : items.length + " notes";
      }
    });
  })();
</script>
{% else %}
No concepts published yet.
{% endif %}
