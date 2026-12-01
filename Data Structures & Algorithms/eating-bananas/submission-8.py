class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_rate = 1
        max_rate = max(piles)
        res = max_rate

        while min_rate <= max_rate:
            avg_rate = (min_rate + max_rate) // 2
            time_to_finish = 0

            for pile in piles:
                eating_hours = (pile + avg_rate - 1 ) // avg_rate
                time_to_finish += eating_hours

            if time_to_finish <= h:
                res = avg_rate
                max_rate = avg_rate - 1
            else:
                min_rate = avg_rate + 1
        
        return res