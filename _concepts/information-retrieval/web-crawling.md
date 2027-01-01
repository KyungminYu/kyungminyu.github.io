---
title: "Web Crawling"
permalink: /notes/information-retrieval/web-crawling/
source_note: "Information Retrieval/Web Crawling.md"
updated_at: "2026-12-30"
folder: "Information Retrieval"
tags: [course/csci572, concept/crawling]
aliases: [웹 크롤링]
---
<!-- Generated concept. Do not edit this copy. -->

# Web Crawling

A crawler repeatedly selects a URL from the frontier, checks policy and politeness, fetches content, parses links, normalizes newly found URLs, and schedules them. Important goals are coverage, freshness, priority, robustness, and distributed coordination.

## Pipeline links

- Produces documents for [Duplicate Detection](/notes/information-retrieval/duplicate-detection/).
- Clean documents feed [Text Processing](/notes/information-retrieval/text-processing/) and [Inverted Index](/notes/information-retrieval/inverted-index/).
- Crawl quality limits the ceiling of [Search Evaluation](/notes/information-retrieval/search-evaluation/).

