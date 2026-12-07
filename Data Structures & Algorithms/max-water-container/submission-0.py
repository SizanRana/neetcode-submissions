class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        maxArea = 0

        while left < right:
            calculatedArea = min(heights[left], heights[right]) * (right - left)
            maxArea = calculatedArea if calculatedArea > maxArea else maxArea
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1 

            

        return maxArea

        