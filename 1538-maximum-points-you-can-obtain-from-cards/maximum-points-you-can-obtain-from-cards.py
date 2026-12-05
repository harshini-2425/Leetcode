class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        if k == n:
            return sum(cardPoints)
        total_sum = sum(cardPoints)
        window_size = n-k
        window_sum = sum(cardPoints[:window_size])
        min_sum = window_sum
        for i in range(window_size,n):
             window_sum += cardPoints[i]
             window_sum -= cardPoints[i-window_size]
             min_sum = min(min_sum,window_sum)
        return total_sum-min_sum