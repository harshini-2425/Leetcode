class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def atMost(k):
            ans = i = 0
            for j in range(len(nums)):
                k -= (nums[j]%2)
                while k<0:
                    k += nums[i]%2
                    i += 1
                ans += j-i+1
            return ans
        return atMost(k)-atMost(k-1)
