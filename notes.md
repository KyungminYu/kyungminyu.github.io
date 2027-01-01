---
layout: page
title: Notes
kicker: Engineering Reference
subtitle: Concise notes on algorithms, systems, distributed computing, and machine learning.
permalink: /notes/
redirect_from:
  - /concepts/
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
    placeholder="Filter notes..."
    aria-label="Filter notes"
  />
</div>

{% assign folder_names = concepts | map: "folder" | compact | uniq | sort %}
<div class="concept-groups" id="concept-groups">
  {% for folder_name in folder_names %}
    {% assign group_items = concepts | where: "folder", folder_name %}
    {% if group_items.size > 0 %}
      <section class="concept-group" data-folder="{{ folder_name | escape }}">
        <div class="concept-group-header">
          <h2 class="concept-group-title">{{ folder_name | escape }}</h2>
          <span class="concept-group-count">{{ group_items.size }}</span>
        </div>
        <ul class="concept-grid">
          {% for concept in group_items %}
            <li>
              <a class="concept-card" href="{{ concept.url | relative_url }}">
                <strong>{{ concept.title | escape }}</strong>
                <span>→</span>
              </a>
            </li>
          {% endfor %}
        </ul>
      </section>
    {% endif %}
  {% endfor %}

  {% assign root_count = 0 %}
  {% for concept in concepts %}
    {% unless concept.folder and concept.folder != "" %}
      {% assign root_count = root_count | plus: 1 %}
    {% endunless %}
  {% endfor %}
  {% if root_count > 0 %}
    <section class="concept-group" data-folder="General">
      {% if folder_names.size > 0 %}
        <div class="concept-group-header">
          <h2 class="concept-group-title">General</h2>
          <span class="concept-group-count">{{ root_count }}</span>
        </div>
      {% endif %}
      <ul class="concept-grid">
        {% for concept in concepts %}
          {% unless concept.folder and concept.folder != "" %}
            <li>
              <a class="concept-card" href="{{ concept.url | relative_url }}">
                <strong>{{ concept.title | escape }}</strong>
                <span>→</span>
              </a>
            </li>
          {% endunless %}
        {% endfor %}
      </ul>
    </section>
  {% endif %}
</div>

<script>
  (function () {
    const input = document.getElementById("concept-search");
    const groupsContainer = document.getElementById("concept-groups");
    const count = document.getElementById("concepts-count");
    if (!input || !groupsContainer) return;

    const groups = Array.from(groupsContainer.querySelectorAll(".concept-group"));
    const totalCount = groupsContainer.querySelectorAll(".concept-grid > li").length;

    input.addEventListener("input", function () {
      const q = input.value.trim().toLowerCase();
      let visible = 0;

      groups.forEach(function (group) {
        const folderMatch = (group.dataset.folder || "").toLowerCase().includes(q);
        const items = Array.from(group.querySelectorAll(".concept-grid > li"));
        let groupVisible = 0;

        items.forEach(function (li) {
          const match = !q || folderMatch || li.textContent.toLowerCase().includes(q);
          li.style.display = match ? "" : "none";
          if (match) {
            groupVisible += 1;
            visible += 1;
          }
        });

        const groupCount = group.querySelector(".concept-group-count");
        if (groupCount) groupCount.textContent = String(groupVisible);
        group.style.display = groupVisible > 0 ? "" : "none";
      });

      if (count) {
        count.textContent = q ? visible + " of " + totalCount + " notes" : totalCount + " notes";
      }
    });
  })();
</script>
{% else %}
No concepts published yet.
{% endif %}
