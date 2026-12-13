from math import inf

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        previous = {
            'can_buy': 0,
            'can_sell': -inf,
            'cool_down': -inf
        }

        for price in prices:
            can_buy = max(previous['cool_down'], previous['can_buy'])
            can_sell = max(previous['can_sell'], previous['can_buy'] - price)
            cool_down = previous['can_sell'] + price

            previous['can_buy'] = can_buy
            previous['can_sell'] = can_sell
            previous['cool_down'] = cool_down

        return max(previous['can_buy'], previous['cool_down'])