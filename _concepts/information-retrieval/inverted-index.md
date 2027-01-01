---
title: "Inverted Index"
permalink: /notes/information-retrieval/inverted-index/
source_note: "Information Retrieval/Inverted Index.md"
updated_at: "2026-12-30"
folder: "Information Retrieval"
tags: [course/csci572, concept/indexing]
aliases: [역색인]
---
<!-- Generated concept. Do not edit this copy. -->

# Inverted Index

An inverted index maps each term to a postings list. A posting can store document ID, term frequency, positions, and field information. The dictionary supports term lookup; postings support Boolean intersection, phrase matching, and ranked scoring.

[Text Processing](/notes/information-retrieval/text-processing/) determines the terms inserted. [Query Processing](/notes/information-retrieval/query-processing/) traverses postings. [TF-IDF and Cosine Similarity](/notes/information-retrieval/tf-idf-and-cosine-similarity/) uses document and collection statistics stored alongside them.

