---
title: "Ablation"
permalink: /notes/machine-learning/core-concepts/ablation/
source_note: "Machine Learning/Core Concepts/Ablation.md"
updated_at: "2027-01-01"
folder: "Machine Learning/Core Concepts"
---
<!-- Generated concept. Do not edit this copy. -->

```
blation (Ablation Study)
```

```
**Ablation (Ablation Study)** is an experimental method in machine learning and systems research where **individual components of a model or system (e.g., a module, loss term, data augmentation, or hyperparameter) are systematically removed or modified to measure their individual contribution to overall performance**.
```

```
- **Origin**: Borrowed from neuroscience and medicine, where removing part of a tissue or brain region reveals what function that part serves.
```

```
- **Purpose**: Even when a full model performs well, an ablation study isolates **which components actually matter** and verifies whether added architectural or algorithmic complexity is justified.
```

```
---
```

```
## Examples
```

```
- **[SimSiam](/notes/machine-learning/ssl/simsiam/)**: Removing `stop-gradient` or the `predictor` causes representation collapse, demonstrating that both components are essential.
```

```
- **[Barlow Twins](/notes/machine-learning/ssl/barlow-twins/)**: Removing the `off-diagonal` loss term tests whether redundancy reduction is necessary to prevent collapsed representations.
```

```
- **[MoCo](/notes/machine-learning/ssl/moco/)**: Varying the momentum coefficient ($m \in [0, 0.999]$) measures how dictionary consistency affects downstream performance.
```