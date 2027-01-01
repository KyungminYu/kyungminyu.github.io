---
title: "Jaccard Similarity"
permalink: /notes/information-retrieval/jaccard-similarity/
source_note: "Information Retrieval/Jaccard Similarity.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/similarity]
---
<!-- Generated concept. Do not edit this copy. -->

# Jaccard Similarity

For sets A and B: `J(A,B) = |A intersect B| / |A union B|`.

In [Duplicate Detection](/notes/information-retrieval/duplicate-detection/), A and B are commonly sets of word shingles. Larger shingles preserve more context but are more sensitive to edits. Direct all-pairs comparison is expensive, motivating [SimHash and LSH](/notes/common/simhash-and-lsh/).

