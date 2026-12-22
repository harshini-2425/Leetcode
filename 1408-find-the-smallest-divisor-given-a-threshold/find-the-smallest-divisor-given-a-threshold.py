class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        l,h = 1,max(nums)
        def isPossible(nums,threshold,mid):
            return sum((num-1)//mid+1 for num in nums) <= threshold
                
        while l<h:
            mid = (l+h)//2
            if isPossible(nums,threshold,mid):
                h = mid
            else:
                l = mid+1
        return l
        