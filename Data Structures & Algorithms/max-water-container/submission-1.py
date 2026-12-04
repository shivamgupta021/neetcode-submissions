class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n - 1
        water = 0

        while left <= right:
            minHeight = min(heights[left], heights[right])
            width = right - left
            area = width * minHeight
            water = max(water, area)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return water
