---
title: "SimHash and LSH"
permalink: /concepts/simhash-and-lsh/
source_note: "SimHash and LSH.md"
tags: [course/csci572, concept/similarity]
aliases: [SimHash, Locality-Sensitive Hashing, LSH]
---
# Generated from the private Obsidian vault. Do not edit here.
# SimHash and LSH

SimHash creates a compact fingerprint such that similar feature-weight vectors tend to have small Hamming distance. Locality-sensitive hashing partitions or hashes signatures so likely neighbors become candidates before exact comparison.

Unlike a cryptographic hash, locality-sensitive methods intentionally preserve similarity. They make web-scale [Duplicate Detection]({{ '/concepts/duplicate-detection/' | relative_url }}) practical and approximate comparisons such as [Jaccard Similarity]({{ '/concepts/jaccard-similarity/' | relative_url }}).

