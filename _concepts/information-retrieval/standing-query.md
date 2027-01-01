---
title: "Standing Query"
permalink: /notes/information-retrieval/standing-query/
source_note: "Information Retrieval/Standing Query.md"
updated_at: "2026-10-16"
folder: "Information Retrieval"
tags: [course/csci572, concept/classification]
aliases: [persistent query, 상시 질의]
---
<!-- Generated concept. Do not edit this copy. -->

# Standing Query

A standing query is stored and repeatedly applied to newly arriving documents. This reverses ordinary retrieval: instead of a new query searching a fixed collection, a fixed query classifies each new document.

Alerts and topic monitors are common examples. A hand-written standing query is therefore a rule-based [text classifier](/notes/information-retrieval/text-classification/), while a learned alert can use the same representations and similarity measures as retrieval.
