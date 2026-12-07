from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        from collections import defaultdict
        import heapq

        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            a = find(a)
            b = find(b)

            if a == b:
                return

            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]

        # Join connected indices
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            heapq.heappush(groups[root], s[i])

        # Build the lexicographically smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(heapq.heappop(groups[root]))

        return ''.join(result)