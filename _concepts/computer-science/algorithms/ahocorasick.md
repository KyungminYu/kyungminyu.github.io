---
title: "AhoCorasick"
permalink: /notes/computer-science/algorithms/ahocorasick/
source_note: "Computer Science/Algorithms/AhoCorasick.md"
updated_at: "2027-01-01"
folder: "Computer Science/Algorithms"
---
<!-- Generated concept. Do not edit this copy. -->

```
from collections import deque
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class Node:
    children: Dict[str, "Node"] = field(default_factory=dict)
    fail: Optional["Node"] = None
    outputs: List[str] = field(default_factory=list)


class AhoCorasick:
    def __init__(self, patterns: List[str]):
        self.root = Node()
        self.root.fail = self.root

        for pattern in patterns:
            self._insert(pattern)

        self._build_failure_links()

    def _insert(self, pattern: str) -> None:
        node = self.root

        for char in pattern:
            if char not in node.children:
                node.children[char] = Node()

            node = node.children[char]

        # 이 노드에서 pattern이 끝남
        node.outputs.append(pattern)

    def _build_failure_links(self) -> None:
        queue = deque()

        # root 바로 아래 노드의 failure link는 root
        for child in self.root.children.values():
            child.fail = self.root
            queue.append(child)

        while queue:
            node = queue.popleft()

            for char, child in node.children.items():
                fallback = node.fail

                # 같은 char로 전진할 수 있는 가장 긴 suffix를 찾음
                while (
                    fallback is not self.root
                    and char not in fallback.children
                ):
                    fallback = fallback.fail

                if char in fallback.children:
                    child.fail = fallback.children[char]
                else:
                    child.fail = self.root

                # suffix 위치에서 끝나는 패턴도 현재 위치에서 발견됨
                child.outputs.extend(child.fail.outputs)

                queue.append(child)

    def search(self, text: str) -> List[Tuple[int, int, str]]:
        """
        Returns:
            (start_index, end_index, matched_pattern)
        """
        matches = []
        node = self.root

        for end_index, char in enumerate(text):
            # 현재 상태에서 char를 받을 수 없으면 suffix로 이동
            while (
                node is not self.root
                and char not in node.children
            ):
                node = node.fail

            # char를 받을 수 있으면 다음 상태로 이동
            if char in node.children:
                node = node.children[char]
            else:
                node = self.root

            # 현재 위치에서 끝나는 모든 패턴 기록
            for pattern in node.outputs:
                start_index = end_index - len(pattern) + 1

                matches.append(
                    (start_index, end_index, pattern)
                )

        return matches
```
