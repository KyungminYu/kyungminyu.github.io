---
title: "Relevance Feedback"
permalink: /concepts/relevance-feedback/
source_note: "Relevance Feedback.md"
tags: [course/csci572, concept/feedback]
aliases: [관련성 피드백]
---
# Generated from the private Obsidian vault. Do not edit here.
# Relevance Feedback

Relevance feedback uses judgments about retrieved documents to improve the next retrieval step. Feedback may be explicit (a user marks relevant/non-relevant) or implicit (clicks, dwell time, skips, and reformulations).

In vector space, the query can move toward relevant-document centroids and away from non-relevant ones. This is the retrieval form of [Rocchio Classification]({{ '/concepts/rocchio-classification/' | relative_url }}). Query suggestions and related searches are broader reformulation mechanisms that address vocabulary mismatch in [Query Processing]({{ '/concepts/query-processing/' | relative_url }}).
