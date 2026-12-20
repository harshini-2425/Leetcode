class Solution:
    def first(self,nums,target):
        left = -1
        l,r=0,len(nums)-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid] == target:
                left = mid
                r = mid-1
            elif nums[mid] > target:
                r = mid-1
            else:
                l=mid+1
        return left
    def last(self,nums,target):
        right = -1
        l,r = 0,len(nums)-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid] == target:
                right =mid
                l = mid+1
            elif nums[mid] > target:
                r = mid-1
            else:
                l = mid+1
        return right
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        f = self.first(nums,target)
        l = self.last(nums,target)
        return [f,l]
            
        