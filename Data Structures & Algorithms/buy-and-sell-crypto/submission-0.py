class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        seen_minimum = prices[0]
        max_profit = 0
        for i in prices:
            if i - seen_minimum > max_profit:
                max_profit = i - seen_minimum
            if i < seen_minimum:
                seen_minimum = i
        return max_profit