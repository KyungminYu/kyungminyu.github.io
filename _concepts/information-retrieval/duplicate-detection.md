---
title: "Duplicate Detection"
permalink: /notes/information-retrieval/duplicate-detection/
source_note: "Information Retrieval/Duplicate Detection.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/deduplication]
aliases: [중복 제거, near duplicate detection]
---
<!-- Generated concept. Do not edit this copy. -->

# Duplicate Detection

Exact duplicates can be detected with cryptographic hashes after suitable normalization. Near duplicates require a similarity representation:

- shingles represent local word sequences;
- [Jaccard Similarity](/notes/information-retrieval/jaccard-similarity/) compares shingle sets;
- [SimHash and LSH](/notes/common/simhash-and-lsh/) turn similarity search into scalable candidate lookup.

Deduplication reduces wasted crawling, index size, and redundant results. It sits between [Web Crawling](/notes/information-retrieval/web-crawling/) and [Inverted Index](/notes/information-retrieval/inverted-index/).

