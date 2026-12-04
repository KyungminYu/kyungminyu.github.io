---
title: "Duplicate Detection"
permalink: /concepts/duplicate-detection/
source_note: "Duplicate Detection.md"
tags: [course/csci572, concept/deduplication]
aliases: [중복 제거, near duplicate detection]
---
# Generated from the private Obsidian vault. Do not edit here.
# Duplicate Detection

Exact duplicates can be detected with cryptographic hashes after suitable normalization. Near duplicates require a similarity representation:

- shingles represent local word sequences;
- [Jaccard Similarity]({{ '/concepts/jaccard-similarity/' | relative_url }}) compares shingle sets;
- [SimHash and LSH]({{ '/concepts/simhash-and-lsh/' | relative_url }}) turn similarity search into scalable candidate lookup.

Deduplication reduces wasted crawling, index size, and redundant results. It sits between [Web Crawling]({{ '/concepts/web-crawling/' | relative_url }}) and [Inverted Index]({{ '/concepts/inverted-index/' | relative_url }}).

