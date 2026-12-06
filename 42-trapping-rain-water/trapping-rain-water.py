class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        res = 0
        leftmax = 0
        rightmax = 0
        while left < right:
            if height[left] < height[right]:
                if height[left] >= leftmax:
                    leftmax = height[left]
                else:
                    res += leftmax - height[left]
                left += 1
            else:
                if height[right] >= rightmax:
                    rightmax = height[right]
                else:
                    res += rightmax-height[right]
                right -= 1

        return res
        