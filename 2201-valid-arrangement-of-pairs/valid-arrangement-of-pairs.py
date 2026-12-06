from collections import defaultdict, Counter
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = Counter()
        outdegree = Counter()

        # Step 1: Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Step 2: Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Step 3: Hierholzer's algorithm
        path = []

        def dfs(node):
            while graph[node]:
                nei = graph[node].pop()
                dfs(nei)

            path.append(node)

        dfs(start)

        # Step 4: Reverse the path
        path.reverse()

        # Step 5: Convert nodes into edges
        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
        