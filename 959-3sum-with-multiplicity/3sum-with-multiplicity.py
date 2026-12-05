class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        n = len(arr)
        res = 0
        arr.sort()
        MOD = 10**9+7
        for i in range(n-2):
            left = i+1
            right = n-1
            while left < right:
                s = arr[i]+arr[left]+arr[right]
                if s < target:
                    left += 1
                elif s > target:
                    right -= 1
                else:
                    ele1 = arr[left]
                    ele2 = arr[right]
                    cnt1 = 0
                    cnt2 = 0
                    while left <= right and ele1 == arr[left]:
                        left += 1
                        cnt1 += 1
                    while left <= right and ele2 == arr[right]:
                        right -= 1
                        cnt2 += 1
                    if ele1 == ele2:
                        res+= (cnt1*(cnt1-1))//2
                    else:
                        res += (cnt1*cnt2)
                    res %= MOD
        return res
        