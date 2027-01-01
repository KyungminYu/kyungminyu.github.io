---
title: "Search Engine Architecture"
permalink: /notes/information-retrieval/search-engine-architecture/
source_note: "Information Retrieval/Search Engine Architecture.md"
updated_at: "2026-12-30"
folder: "Information Retrieval"
tags: [course/csci572, concept/search-engine]
aliases: [검색 엔진 구조]
---
<!-- Generated concept. Do not edit this copy. -->

# Search Engine Architecture

`Web -> crawler -> parser -> deduplication -> index -> query processing -> ranking -> results`

Each stage changes the representation of information. [Web Crawling](/notes/information-retrieval/web-crawling/) acquires pages, [Duplicate Detection](/notes/information-retrieval/duplicate-detection/) controls redundancy, [Text Processing](/notes/information-retrieval/text-processing/) produces terms, and [Inverted Index](/notes/information-retrieval/inverted-index/) enables fast lookup. [Query Processing](/notes/information-retrieval/query-processing/) retrieves candidates, while [Information Retrieval Models](/notes/information-retrieval/information-retrieval-models/) assign scores. The output is judged with [Search Evaluation](/notes/information-retrieval/search-evaluation/).

## Design tensions

- coverage vs. freshness
- quality vs. latency
- index size vs. query speed
- precision vs. recall

