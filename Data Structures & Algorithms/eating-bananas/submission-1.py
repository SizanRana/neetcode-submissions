import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        result = r

        while l <= r:
            mid = l + ((r - l) // 2)

            total_time = 0
            for b in piles:
                total_time += math.ceil(b / mid)
            
            if total_time <= h:
                r = mid - 1
                result = min(result, mid)
            elif total_time > h:
                l = mid + 1

        return result


        