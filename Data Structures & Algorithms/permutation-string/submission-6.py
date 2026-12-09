class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        seen1, seen2 = [0] * 26, [0] * 26

        for word in s1:
            seen1[ord(word) - ord('a')] += 1
        
        low, high = 0, 0

        while high < m:
            if seen1 == seen2:
                return True

            seen2[ord(s2[high]) - ord('a')] += 1
            high += 1

            if high - low > n:
                seen2[ord(s2[low]) - ord('a')] -= 1
                low += 1

        return seen1 == seen2