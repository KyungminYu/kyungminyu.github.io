---
title: "Search Engine Architecture"
permalink: /concepts/search-engine-architecture/
source_note: "Search Engine Architecture.md"
tags: [course/csci572, concept/search-engine]
aliases: [검색 엔진 구조]
---
<!-- Generated concept. Do not edit this copy. -->

# Search Engine Architecture

`Web -> crawler -> parser -> deduplication -> index -> query processing -> ranking -> results`

Each stage changes the representation of information. [Web Crawling](/concepts/web-crawling/) acquires pages, [Duplicate Detection](/concepts/duplicate-detection/) controls redundancy, [Text Processing](/concepts/text-processing/) produces terms, and [Inverted Index](/concepts/inverted-index/) enables fast lookup. [Query Processing](/concepts/query-processing/) retrieves candidates, while [Information Retrieval Models](/concepts/information-retrieval-models/) assign scores. The output is judged with [Search Evaluation](/concepts/search-evaluation/).

## Design tensions

- coverage vs. freshness
- quality vs. latency
- index size vs. query speed
- precision vs. recall

Back: CSCI 572 - Course Map

