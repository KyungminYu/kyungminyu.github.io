---
title: "Web Crawling"
permalink: /concepts/web-crawling/
source_note: "Web Crawling.md"
tags: [course/csci572, concept/crawling]
aliases: [웹 크롤링]
---
<!-- Generated concept. Do not edit this copy. -->

# Web Crawling

A crawler repeatedly selects a URL from the frontier, checks policy and politeness, fetches content, parses links, normalizes newly found URLs, and schedules them. Important goals are coverage, freshness, priority, robustness, and distributed coordination.

## Pipeline links

- Produces documents for [Duplicate Detection](/concepts/duplicate-detection/).
- Clean documents feed [Text Processing](/concepts/text-processing/) and [Inverted Index](/concepts/inverted-index/).
- Crawl quality limits the ceiling of [Search Evaluation](/concepts/search-evaluation/).

Back: Week 3 - Crawling and Deduplication

