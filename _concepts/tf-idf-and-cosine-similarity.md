---
title: "TF-IDF and Cosine Similarity"
permalink: /concepts/tf-idf-and-cosine-similarity/
source_note: "TF-IDF and Cosine Similarity.md"
tags: [course/csci572, concept/ranking]
aliases: [TF-IDF, cosine similarity]
---
# Generated from the private Obsidian vault. Do not edit here.
# TF-IDF and Cosine Similarity

Term frequency captures importance within a document. Inverse document frequency downweights collection-wide common terms: `idf(t) = log(N / df(t))`. Their product yields a sparse document vector. Cosine similarity compares query and document direction while reducing the effect of document length.

This is a classic [vector-space model]({{ '/concepts/information-retrieval-models/' | relative_url }}). Its statistics come from the [Inverted Index]({{ '/concepts/inverted-index/' | relative_url }}), and its rankings can be measured with [Ranked Retrieval Metrics]({{ '/concepts/ranked-retrieval-metrics/' | relative_url }}).

