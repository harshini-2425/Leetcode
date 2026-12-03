from collections import defaultdict, deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create two graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Step 3: Build both graphs
        for i in range(n):
            for prev in beforeItems[i]:

                # Item dependency: prev -> i
                item_graph[prev].append(i)
                item_indegree[i] += 1

                # Group dependency
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Step 4: Topological sort of items
        def topo_sort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            if len(result) == size:
                return result

            return []

        # Step 5: Sort groups
        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Step 6: Sort items
        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Step 7: Collect items according to their groups
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Step 8: Combine groups in topological order
        ans = []

        for g in sorted_groups:
            ans.extend(group_items[g])

        return ans
        