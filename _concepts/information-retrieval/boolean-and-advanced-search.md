---
title: "Boolean and Advanced Search"
permalink: /notes/information-retrieval/boolean-and-advanced-search/
source_note: "Information Retrieval/Boolean and Advanced Search.md"
updated_at: "2026-10-16"
folder: "Information Retrieval"
tags: [course/csci572, concept/querying]
aliases: [Boolean retrieval, Advanced search operators]
---
<!-- Generated concept. Do not edit this copy. -->

# Boolean and Advanced Search

Boolean retrieval treats the postings for each term as a set: `AND` is intersection, `OR` is union, and exclusion removes a set. Exact phrases additionally require ordered, adjacent positions in a positional [Inverted Index](/notes/information-retrieval/inverted-index/).

Advanced operators such as `site:`, `intitle:`, `inurl:`, and `filetype:` act as control signals that constrain fields or sources. They are parsed by [Query Processing](/notes/information-retrieval/query-processing/) rather than matched as ordinary document text. Operator support is product-dependent and can change, so important searches should be verified against current behavior.

Query meaning depends on precedence and grouping. A parse tree makes the execution order explicit and connects search syntax to expression parsing in programming languages.
