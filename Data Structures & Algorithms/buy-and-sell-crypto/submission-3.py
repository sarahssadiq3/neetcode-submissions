class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0

        min_price = prices[0]
        R = 1

        for R in range(len(prices)):
            profit = prices[R] - min_price
            if profit > max_profit:
                max_profit = profit
            if min_price > prices[R]:
                min_price = prices[R]
        return max_profit
