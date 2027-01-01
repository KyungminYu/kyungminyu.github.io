---
title: "MapReduce"
permalink: /notes/common/mapreduce/
source_note: "Common/MapReduce.md"
updated_at: "2027-01-01"
folder: "Common"
tags:
  - concept/distributed-processing
aliases:
  - Map Reduce
---
<!-- Generated concept. Do not edit this copy. -->

MapReduce processes large collections by applying a `map` function independently to input records, grouping intermediate key-value pairs by key during shuffle, and applying `reduce` to each grouped key.

For distributed inverted-index construction:

- Map emits `(term, document/posting information)` for parsed documents.
- Shuffle groups all values for the same term.
- Reduce merges them into the term's postings list.

The model enables data-parallel processing and failure recovery, but shuffle traffic, skewed keys, and multi-stage algorithms can be expensive. A combiner can reduce network traffic when the operation is safe to aggregate locally.
