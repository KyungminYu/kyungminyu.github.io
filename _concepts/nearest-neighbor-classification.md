---
title: "Nearest Neighbor Classification"
permalink: /concepts/nearest-neighbor-classification/
source_note: "Nearest Neighbor Classification.md"
tags: [course/csci572, concept/classification]
aliases: [k-NN, K nearest neighbors]
---
# Generated from the private Obsidian vault. Do not edit here.
# Nearest Neighbor Classification

1-NN labels a new vector with the class of its closest labeled example. k-NN uses a majority vote among the closest \(k\) examples, reducing sensitivity to one mislabeled point; odd \(k\) helps avoid binary ties.

It is a lazy learner: training mainly stores the examples, while distance computation happens at prediction time. Euclidean or cosine distance can be used depending on representation.

Exact comparison against every vector is expensive at scale. Approximate nearest-neighbor indexes prune most of the space, trading some recall for speed. The same operation underlies vector retrieval and RAG as well as [Text Classification]({{ '/concepts/text-classification/' | relative_url }}).
