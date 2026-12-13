from math import inf
from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        can_buy, can_sell, cool_down = 0, -inf, -inf

        for price in prices:
            new_can_buy = max(cool_down, can_buy)
            new_can_sell = max(can_sell, can_buy - price)
            new_cool_down = can_sell + price

            can_buy, can_sell, cool_down = new_can_buy, new_can_sell, new_cool_down

        return max(can_buy, cool_down)