class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0 
        for i in range (len(prices)-1):
            if maxProfit < max(prices[i+1::]) - prices[i]:
                maxProfit = max(prices[i+1::]) - prices[i]
        return maxProfit        