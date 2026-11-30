class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i, j = 0, n - 1

        ans = 0

        while i < j:
            ans = max(min(heights[i], heights[j]) * (j - i), ans)
            if heights[i] <= heights[j]:
                i += 1
            elif heights[j] < heights[i]:
                j -= 1

        return ans
