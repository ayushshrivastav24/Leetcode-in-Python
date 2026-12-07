
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Assign unique groups to ungrouped items
        G = m
        for i in range(n):
            if group[i] == -1:
                group[i] = G
                G += 1

        # Create graphs
        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(G)]

        itemIndegree = [0] * n
        groupIndegree = [0] * G

        # Build dependency graphs
        for v in range(n):
            for u in beforeItems[v]:

                if group[u] == group[v]:
                    itemGraph[u].append(v)
                    itemIndegree[v] += 1
                else:
                    groupGraph[group[u]].append(group[v])
                    groupIndegree[group[v]] += 1

        # Topological sort of items
        def topoSort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in graph[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        q.append(v)

            if len(order) != len(indegree):
                return []

            return order

        # Sort items
        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        # Sort groups
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        # Group items according to their sorted order
        groupItems = [[] for _ in range(G)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Build final answer
        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans
