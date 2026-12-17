class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        L = [1] * n
        R = [1] * n

        # Longest arithmetic subarray ending at i
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        # Longest arithmetic subarray starting at i
        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        # Maximum without replacement
        ans = max(max(L), max(R))

        # Try replacing every index
        for i in range(n):

            # Extend only the left side
            if i > 0:
                ans = max(ans, L[i - 1] + 1)

            # Extend only the right side
            if i < n - 1:
                ans = max(ans, R[i + 1] + 1)

            # Try combining left and right sides
            if i > 0 and i < n - 1:

                total = nums[i - 1] + nums[i + 1]

                # Replacement must be an integer
                if total % 2 == 0:

                    d = (nums[i + 1] - nums[i - 1]) // 2

                    left = 1
                    right = 1

                    # Check whether left side has difference d
                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        left = L[i - 1]

                    # Check whether right side has difference d
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        right = R[i + 1]

                    ans = max(ans, left + 1 + right)

        return min(ans, n)
        