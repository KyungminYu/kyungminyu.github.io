---
title: "Rocchio Classification"
permalink: /concepts/rocchio-classification/
source_note: "Rocchio Classification.md"
tags: [course/csci572, concept/classification]
aliases: [centroid classifier, Rocchio]
---
# Generated from the private Obsidian vault. Do not edit here.
# Rocchio Classification

Rocchio represents each class by the centroid of its labeled document vectors:

\[
\vec{\mu}_c=\frac{1}{|D_c|}\sum_{\vec d\in D_c}\vec d
\]

A new document receives the label of the nearest centroid. For two classes, the perpendicular bisector between centroids is a simple decision boundary; multiple centroids form a Voronoi-style partition.

With [Relevance Feedback]({{ '/concepts/relevance-feedback/' | relative_url }}), the query or prototype moves toward relevant examples and away from non-relevant examples. Rocchio compresses each class into a prototype, unlike [Nearest Neighbor Classification]({{ '/concepts/nearest-neighbor-classification/' | relative_url }}), which retains individual examples.
