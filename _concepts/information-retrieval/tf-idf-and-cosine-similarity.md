---
title: "TF-IDF and Cosine Similarity"
permalink: /notes/information-retrieval/tf-idf-and-cosine-similarity/
source_note: "Information Retrieval/TF-IDF and Cosine Similarity.md"
updated_at: "2026-10-02"
folder: "Information Retrieval"
tags: [course/csci572, concept/ranking]
aliases: [TF-IDF, cosine similarity]
---
<!-- Generated concept. Do not edit this copy. -->

# TF-IDF and Cosine Similarity

Term frequency captures importance within a document. Inverse document frequency downweights collection-wide common terms: `idf(t) = log(N / df(t))`. Their product yields a sparse document vector. Cosine similarity compares query and document direction while reducing the effect of document length.

This is a classic [vector-space model](/notes/information-retrieval/information-retrieval-models/). Its statistics come from the [Inverted Index](/notes/information-retrieval/inverted-index/), and its rankings can be measured with [Ranked Retrieval Metrics](/notes/information-retrieval/ranked-retrieval-metrics/).

