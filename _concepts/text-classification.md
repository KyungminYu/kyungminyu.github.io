---
title: "Text Classification"
permalink: /concepts/text-classification/
source_note: "Text Classification.md"
tags: [course/csci572, concept/classification]
aliases: [document classification, 문서 분류]
---
# Generated from the private Obsidian vault. Do not edit here.
# Text Classification

Text classification maps a document to one or more predefined labels, such as spam/ham, topic, language, or sentiment. Approaches include manual taxonomy assignment, hand-written rules, and supervised learning from labeled examples.

A bag-of-words representation turns each document into a sparse term vector. That makes [TF-IDF and Cosine Similarity]({{ '/concepts/tf-idf-and-cosine-similarity/' | relative_url }}), centroids, and nearest neighbors reusable across retrieval and classification. Feature choice matters because frequent terms are not always discriminative.

Main methods from the lecture: [Rocchio Classification]({{ '/concepts/rocchio-classification/' | relative_url }}) and [Nearest Neighbor Classification]({{ '/concepts/nearest-neighbor-classification/' | relative_url }}). A [Standing Query]({{ '/concepts/standing-query/' | relative_url }}) is a persistent rule-based special case.
