class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        initial = 0
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = width * height
            if initial < area:
                initial = area
            elif heights[right] < heights[left]:
                right -= 1
            else:
                left += 1
        return initial


