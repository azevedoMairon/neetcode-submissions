class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L, R = 0, len(heights) - 1
        result = 0

        while L < R:
            distance = R - L
            min_height = min(heights[L], heights[R])
            current_volume = min_height * distance

            result = max(result, current_volume)

            if heights[L] < heights[R]:
                L += 1
            elif heights[L] > heights[R]:
                R -= 1
            else:
                R -= 1

        return result