class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        if target < letters[0] or target >= letters[-1]:
            return letters[0]
        l = 0
        h = len(letters)-1
        while l<=h:
            mid=(l+h)//2
            if letters[mid] > target:
                h = mid-1
            elif letters[mid] <= target:
                l = mid+1
        return letters[l]
            
        