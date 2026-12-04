---
title: "Query Processing"
permalink: /concepts/query-processing/
source_note: "Query Processing.md"
tags: [course/csci572, concept/querying]
aliases: [질의 처리]
---
# Generated from the private Obsidian vault. Do not edit here.
# Query Processing

The query is parsed, normalized through [Text Processing]({{ '/concepts/text-processing/' | relative_url }}), translated into operations over the [Inverted Index]({{ '/concepts/inverted-index/' | relative_url }}), and scored using an [IR model]({{ '/concepts/information-retrieval-models/' | relative_url }}). Positional postings enable phrases and proximity; fields and Boolean operators constrain candidates; ranking weights order them.

Query reformulation and vocabulary mismatch connect user intent to the system representation. The final list is assessed by [Search Evaluation]({{ '/concepts/search-evaluation/' | relative_url }}).

