class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minTillNow = max(prices)
        profit = 0
        for i in prices:
            profit = max(profit, (i-minTillNow))
            minTillNow = min(minTillNow, i)
        return profit
        