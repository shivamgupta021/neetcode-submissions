class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        ans = 0

        left, right = 0, 0

        while right < len(s):
            if s[right] in seen:
                seen.remove(s[left])
                left += 1
            else:
                seen.add(s[right])
                ans = max(ans, (right - left + 1))    
                right += 1

        return max(ans, right - left)