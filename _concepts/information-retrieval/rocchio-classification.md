---
title: "Rocchio Classification"
permalink: /notes/information-retrieval/rocchio-classification/
source_note: "Information Retrieval/Rocchio Classification.md"
updated_at: "2026-12-03"
folder: "Information Retrieval"
tags: [course/csci572, concept/classification]
aliases: [centroid classifier, Rocchio]
---
<!-- Generated concept. Do not edit this copy. -->

Rocchio represents each class by the centroid of its labeled document vectors:

$$\vec{\mu}_c=\frac{1}{|D_c|}\sum_{\vec d\in D_c}\vec d$$

A new document receives the label of the nearest centroid. For two classes, the perpendicular bisector between centroids is a simple decision boundary; multiple centroids form a Voronoi-style partition.

With [Relevance Feedback](/notes/information-retrieval/relevance-feedback/), the query or prototype moves toward relevant examples and away from non-relevant examples. Rocchio compresses each class into a prototype, unlike [Nearest Neighbor Classification](/notes/common/nearest-neighbor-classification/), which retains individual examples.
