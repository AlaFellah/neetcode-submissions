class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0,1
        maxP = 0 
        while r < len(prices):
            p = 0
            if prices[r] > prices[l]:
                p = prices[r] - prices [l]
                maxP = max(p, maxP)

            else:
                l = r 
            r += 1
        return maxP
