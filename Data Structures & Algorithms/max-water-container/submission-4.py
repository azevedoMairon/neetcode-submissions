class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0

        left, right = 0, len(heights) - 1
        while left < right:
            width = right - left
            shortest = min(heights[left], heights[right])

            volume = shortest * width
            if volume > max_area:
                max_area = volume

            if heights[left] < heights[right]:
                left += 1
            elif heights[left] > heights[right]:
                right -= 1
            else:
                right -= 1

        return max_area