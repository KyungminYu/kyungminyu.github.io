---
title: "Text Classification"
permalink: /notes/information-retrieval/text-classification/
source_note: "Information Retrieval/Text Classification.md"
updated_at: "2026-10-16"
folder: "Information Retrieval"
tags: [course/csci572, concept/classification]
aliases: [document classification, 문서 분류]
---
<!-- Generated concept. Do not edit this copy. -->

# Text Classification

Text classification maps a document to one or more predefined labels, such as spam/ham, topic, language, or sentiment. Approaches include manual taxonomy assignment, hand-written rules, and supervised learning from labeled examples.

A bag-of-words representation turns each document into a sparse term vector. That makes [TF-IDF and Cosine Similarity](/notes/information-retrieval/tf-idf-and-cosine-similarity/), centroids, and nearest neighbors reusable across retrieval and classification. Feature choice matters because frequent terms are not always discriminative.

Main methods from the lecture: [Rocchio Classification](/notes/information-retrieval/rocchio-classification/) and [Nearest Neighbor Classification](/notes/common/nearest-neighbor-classification/). A [Standing Query](/notes/information-retrieval/standing-query/) is a persistent rule-based special case.
