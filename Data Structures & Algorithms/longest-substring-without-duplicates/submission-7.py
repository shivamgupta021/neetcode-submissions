class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0
        
        ans = 1
        seen = set()
        ptr1, ptr2 = 0, 1
        seen.add(s[ptr1])

        while ptr2 < len(s):
            if s[ptr2] in seen:
                ans = max(ans, ptr2 - ptr1)
                seen.remove(s[ptr1])
                ptr1 += 1
            else:
                seen.add(s[ptr2])
                ptr2 += 1


        return max(ans, ptr2 - ptr1)