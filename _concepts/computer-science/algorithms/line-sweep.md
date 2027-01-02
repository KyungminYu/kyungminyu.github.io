---
title: "Line Sweep"
permalink: /notes/computer-science/algorithms/line-sweep/
source_note: "Computer Science/Algorithms/Line Sweep.md"
updated_at: "2027-01-01"
folder: "Computer Science/Algorithms"
---
<!-- Generated concept. Do not edit this copy. -->

**Sort the points where changes happen, then process them in order while updating the current state.**

Example: `A: [1, 5)`, `B: [3, 7)`

| Time | Event    | Active |
| ---- | -------- | ------ |
| 1    | Add A    | A      |
| 3    | Add B    | A, B   |
| 5    | Remove A | B      |
| 7    | Remove B | None   |

Result: `1–3: A`, `3–5: A,B`, `5–7: B`.

**Steps**

1. Convert each interval into **start and end events**.
2. **Sort events** by position or time.
3. Record the interval from the **previous position to the current position** using the existing state.
4. Apply all events at the current position.

Remember: **Sort events → Record the previous interval → Update the state.**

```

```