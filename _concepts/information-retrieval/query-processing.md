---
title: "Query Processing"
permalink: /notes/information-retrieval/query-processing/
source_note: "Information Retrieval/Query Processing.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/querying]
aliases: [질의 처리]
---
<!-- Generated concept. Do not edit this copy. -->

# Query Processing

The query is parsed, normalized through [Text Processing](/notes/information-retrieval/text-processing/), translated into operations over the [Inverted Index](/notes/information-retrieval/inverted-index/), and scored using an [IR model](/notes/information-retrieval/information-retrieval-models/). Positional postings enable phrases and proximity; fields and Boolean operators constrain candidates; ranking weights order them.

Query reformulation and vocabulary mismatch connect user intent to the system representation. The final list is assessed by [Search Evaluation](/notes/information-retrieval/search-evaluation/).

