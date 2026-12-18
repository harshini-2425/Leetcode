class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Prefix sum of nums
        prefix_nums = [0] * n
        prefix_nums[0] = nums[0]

        for i in range(1, n):
            prefix_nums[i] = prefix_nums[i - 1] + nums[i]

        # Prefix sum of cost
        cost_prefix = [0] * (n + 1)

        for i in range(n):
            cost_prefix[i + 1] = cost_prefix[i] + cost[i]

        # Suffix sum of cost
        suffix_cost = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            suffix_cost[i] = suffix_cost[i + 1] + cost[i]

        # dp[i] = minimum additional cost for suffix starting at i
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # Calculate DP from right to left
        for i in range(n - 1, -1, -1):

            for j in range(i, n):

                # Sum of cost[i...j]
                segment_cost = cost_prefix[j + 1] - cost_prefix[i]

                # Cost contributed by this segment
                current = prefix_nums[j] * segment_cost

                # Penalty for creating a cut after j
                current += k * suffix_cost[j + 1]

                # Cost of dividing the remaining suffix
                current += dp[j + 1]

                dp[i] = min(dp[i], current)

        # Add the constant base cost
        return dp[0] + k * cost_prefix[n]

        