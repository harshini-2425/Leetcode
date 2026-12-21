class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        st,ed = 0,len(arr)
        while st < ed:
            mid = (st+ed)//2
            if arr[mid]-mid-1 < k:
                st = mid+1
            else:
                ed = mid
        return ed+k 
        