---
title: "Inverted Index"
permalink: /concepts/inverted-index/
source_note: "Inverted Index.md"
tags: [course/csci572, concept/indexing]
aliases: [역색인]
---
# Generated from the private Obsidian vault. Do not edit here.
# Inverted Index

An inverted index maps each term to a postings list. A posting can store document ID, term frequency, positions, and field information. The dictionary supports term lookup; postings support Boolean intersection, phrase matching, and ranked scoring.

[Text Processing]({{ '/concepts/text-processing/' | relative_url }}) determines the terms inserted. [Query Processing]({{ '/concepts/query-processing/' | relative_url }}) traverses postings. [TF-IDF and Cosine Similarity]({{ '/concepts/tf-idf-and-cosine-similarity/' | relative_url }}) uses document and collection statistics stored alongside them.

Back: Week 4 - IR Basics and Inverted Indexes

