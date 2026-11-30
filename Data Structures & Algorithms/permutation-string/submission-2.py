class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        if m < n:
            return False

        seen1 = [0] * 26
        seen2 = [0] * 26     

        for char in s1:
            seen1[ord(char) - ord('a')] += 1
        
        left = 0
        right = 0

        while right < m:
            if seen1 == seen2:
                return True
            seen2[ord(s2[right]) - ord('a')] += 1
            right += 1

            if right - left > n:
                seen2[ord(s2[left]) - ord('a')] -= 1
                left += 1


        return seen1 == seen2

        
