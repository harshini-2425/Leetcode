class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        low,high = 0,nums[-1]-nums[0]
        while low < high:
            mid = (low+high)//2
            if self.count(nums,mid) < k:
                low = mid+1
            else:
                high = mid 
        return low
    def count(self,nums,dist):
        c = l = 0 
        for r in range(len(nums)):
            while nums[r] - nums[l] > dist:
                l += 1
            c += r-l
        return c