---
title: "Information Retrieval Models"
permalink: /notes/information-retrieval/information-retrieval-models/
source_note: "Information Retrieval/Information Retrieval Models.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/retrieval]
aliases: [IR models, 검색 모델]
---
<!-- Generated concept. Do not edit this copy. -->

# Information Retrieval Models

- Boolean model: exact set logic; transparent but naturally unranked.
- Vector space model: represents queries and documents as weighted vectors; often uses [TF-IDF and Cosine Similarity](/notes/information-retrieval/tf-idf-and-cosine-similarity/).
- Probabilistic/language models: rank by estimated relevance or probability of generating the query.

All models consume representations built by [Text Processing](/notes/information-retrieval/text-processing/) and [Inverted Index](/notes/information-retrieval/inverted-index/), then produce rankings measured by [Search Evaluation](/notes/information-retrieval/search-evaluation/).

