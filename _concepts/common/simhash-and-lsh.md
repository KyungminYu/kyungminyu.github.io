---
title: "SimHash and LSH"
permalink: /notes/common/simhash-and-lsh/
source_note: "Common/SimHash and LSH.md"
updated_at: "2027-01-01"
folder: "Common"
tags:
  - concept/similarity
aliases:
  - SimHash
  - Locality-Sensitive Hashing
  - LSH
---
<!-- Generated concept. Do not edit this copy. -->

SimHash creates a compact fingerprint such that similar feature-weight vectors tend to have small Hamming distance. Locality-sensitive hashing partitions or hashes signatures so likely neighbors become candidates before exact comparison.

Unlike a cryptographic hash, locality-sensitive methods intentionally preserve similarity. They make web-scale [Duplicate Detection](/notes/information-retrieval/duplicate-detection/) practical and approximate comparisons such as [Jaccard Similarity](/notes/information-retrieval/jaccard-similarity/).

