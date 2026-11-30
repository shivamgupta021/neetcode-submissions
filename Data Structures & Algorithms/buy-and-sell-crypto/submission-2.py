class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currentMin = prices[0]
        profit = 0

        for i in range(1, len(prices)):
            profit = max(profit, prices[i] - currentMin)
            currentMin = min(currentMin, prices[i])

        return profit    



        