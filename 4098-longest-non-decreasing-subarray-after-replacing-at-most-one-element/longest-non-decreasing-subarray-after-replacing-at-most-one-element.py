class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # pref[i] = longest non-decreasing subarray ending at i
        pref = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1

        # suff[i] = longest non-decreasing subarray starting at i
        suff = [1] * n

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Answer without combining both sides
        ans = max(max(pref), max(suff))

        # Try replacing each index
        for i in range(n):
            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i < n - 1 else 0

            # Try joining left and right through index i
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left + 1 + right)

            # Replace at the boundary or extend only one side
            ans = max(ans, left + 1, right + 1)

        return min(ans, n)

        