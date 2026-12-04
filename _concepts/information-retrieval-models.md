---
title: "Information Retrieval Models"
permalink: /concepts/information-retrieval-models/
source_note: "Information Retrieval Models.md"
tags: [course/csci572, concept/retrieval]
aliases: [IR models, 검색 모델]
---
# Generated from the private Obsidian vault. Do not edit here.
# Information Retrieval Models

- Boolean model: exact set logic; transparent but naturally unranked.
- Vector space model: represents queries and documents as weighted vectors; often uses [TF-IDF and Cosine Similarity]({{ '/concepts/tf-idf-and-cosine-similarity/' | relative_url }}).
- Probabilistic/language models: rank by estimated relevance or probability of generating the query.

All models consume representations built by [Text Processing]({{ '/concepts/text-processing/' | relative_url }}) and [Inverted Index]({{ '/concepts/inverted-index/' | relative_url }}), then produce rankings measured by [Search Evaluation]({{ '/concepts/search-evaluation/' | relative_url }}).

