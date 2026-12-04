---
title: "Search Engine Architecture"
permalink: /concepts/search-engine-architecture/
source_note: "Search Engine Architecture.md"
tags: [course/csci572, concept/search-engine]
aliases: [검색 엔진 구조]
---
# Generated from the private Obsidian vault. Do not edit here.
# Search Engine Architecture

`Web -> crawler -> parser -> deduplication -> index -> query processing -> ranking -> results`

Each stage changes the representation of information. [Web Crawling]({{ '/concepts/web-crawling/' | relative_url }}) acquires pages, [Duplicate Detection]({{ '/concepts/duplicate-detection/' | relative_url }}) controls redundancy, [Text Processing]({{ '/concepts/text-processing/' | relative_url }}) produces terms, and [Inverted Index]({{ '/concepts/inverted-index/' | relative_url }}) enables fast lookup. [Query Processing]({{ '/concepts/query-processing/' | relative_url }}) retrieves candidates, while [Information Retrieval Models]({{ '/concepts/information-retrieval-models/' | relative_url }}) assign scores. The output is judged with [Search Evaluation]({{ '/concepts/search-evaluation/' | relative_url }}).

## Design tensions

- coverage vs. freshness
- quality vs. latency
- index size vs. query speed
- precision vs. recall

Back: CSCI 572 - Course Map

