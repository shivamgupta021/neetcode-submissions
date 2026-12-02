class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        ans = high
        
        while low <= high:
            mid = (low + high) // 2
            hours = 0
            for pile in piles:
                if pile < mid:
                    hours += 1
                else:
                    hours += (pile + mid - 1) // mid
            if hours <= h:
                ans = min(ans, mid)
                high = mid - 1
            else:
                low = mid + 1
                    
        return ans

