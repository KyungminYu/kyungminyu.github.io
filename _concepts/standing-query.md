---
title: "Standing Query"
permalink: /concepts/standing-query/
source_note: "Standing Query.md"
tags: [course/csci572, concept/classification]
aliases: [persistent query, 상시 질의]
---
# Generated from the private Obsidian vault. Do not edit here.
# Standing Query

A standing query is stored and repeatedly applied to newly arriving documents. This reverses ordinary retrieval: instead of a new query searching a fixed collection, a fixed query classifies each new document.

Alerts and topic monitors are common examples. A hand-written standing query is therefore a rule-based [text classifier]({{ '/concepts/text-classification/' | relative_url }}), while a learned alert can use the same representations and similarity measures as retrieval.
