class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        seen = set()
        ans = 1

        left, right = 0, 1
        seen.add(s[left])

        while right < len(s):
            if s[right] in seen:
                ans = max(ans, right - left)
                seen.remove(s[left])
                left += 1
            else:
                seen.add(s[right])
                right += 1

        return max(ans, right - left)
