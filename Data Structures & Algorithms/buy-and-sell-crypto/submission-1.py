class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = curr = answer = 0

        for right in range(len(prices) - 1):
            right += 1
            while prices[left] > prices[right]:
                left = right
            answer = max(answer, prices[right]-prices[left])

        return answer

        