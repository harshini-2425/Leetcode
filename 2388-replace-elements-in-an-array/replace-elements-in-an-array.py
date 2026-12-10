class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}

        # Store each number and its index
        for i in range(len(nums)):
            pos[nums[i]] = i

        # Apply operations
        for old, new in operations:
            idx = pos[old]

            nums[idx] = new

            del pos[old]
            pos[new] = idx

        return nums
        