---
title: "Jaccard Similarity"
permalink: /concepts/jaccard-similarity/
source_note: "Jaccard Similarity.md"
tags: [course/csci572, concept/similarity]
---
# Generated from the private Obsidian vault. Do not edit here.
# Jaccard Similarity

For sets A and B: `J(A,B) = |A intersect B| / |A union B|`.

In [Duplicate Detection]({{ '/concepts/duplicate-detection/' | relative_url }}), A and B are commonly sets of word shingles. Larger shingles preserve more context but are more sensitive to edits. Direct all-pairs comparison is expensive, motivating [SimHash and LSH]({{ '/concepts/simhash-and-lsh/' | relative_url }}).

