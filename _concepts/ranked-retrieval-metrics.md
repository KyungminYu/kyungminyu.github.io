---
title: "Ranked Retrieval Metrics"
permalink: /concepts/ranked-retrieval-metrics/
source_note: "Ranked Retrieval Metrics.md"
tags: [course/csci572, concept/evaluation]
aliases: [AP, MAP, DCG, NDCG]
---
# Generated from the private Obsidian vault. Do not edit here.
# Ranked Retrieval Metrics

- Precision@k: relevance density in the first k results.
- Average Precision: averages precision at ranks where relevant documents appear.
- MAP: mean AP across queries.
- DCG: discounts gain at lower ranks.
- NDCG: divides DCG by the ideal ranking, supporting graded relevance and cross-query comparison.

These extend [Precision and Recall]({{ '/concepts/precision-and-recall/' | relative_url }}) by valuing result order. They evaluate rankings produced by [TF-IDF and Cosine Similarity]({{ '/concepts/tf-idf-and-cosine-similarity/' | relative_url }}) and other [Information Retrieval Models]({{ '/concepts/information-retrieval-models/' | relative_url }}).

