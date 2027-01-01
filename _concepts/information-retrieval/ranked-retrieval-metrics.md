---
title: "Ranked Retrieval Metrics"
permalink: /notes/information-retrieval/ranked-retrieval-metrics/
source_note: "Information Retrieval/Ranked Retrieval Metrics.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/evaluation]
aliases: [AP, MAP, DCG, NDCG]
---
<!-- Generated concept. Do not edit this copy. -->

# Ranked Retrieval Metrics

- Precision@k: relevance density in the first k results.
- Average Precision: averages precision at ranks where relevant documents appear.
- MAP: mean AP across queries.
- DCG: discounts gain at lower ranks.
- NDCG: divides DCG by the ideal ranking, supporting graded relevance and cross-query comparison.

These extend [Precision and Recall](/notes/common/precision-and-recall/) by valuing result order. They evaluate rankings produced by [TF-IDF and Cosine Similarity](/notes/information-retrieval/tf-idf-and-cosine-similarity/) and other [Information Retrieval Models](/notes/information-retrieval/information-retrieval-models/).

