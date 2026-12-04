---
title: "Precision and Recall"
permalink: /concepts/precision-and-recall/
source_note: "Precision and Recall.md"
tags: [course/csci572, concept/evaluation]
---
# Generated from the private Obsidian vault. Do not edit here.
# Precision and Recall

- Precision = relevant retrieved / all retrieved
- Recall = relevant retrieved / all relevant
- F1 = harmonic mean of precision and recall

High precision suppresses false positives; high recall suppresses false negatives. The right balance depends on the task. These measures ignore ordering, so ranked search also needs [Ranked Retrieval Metrics]({{ '/concepts/ranked-retrieval-metrics/' | relative_url }}).

Parent: [Search Evaluation]({{ '/concepts/search-evaluation/' | relative_url }})

