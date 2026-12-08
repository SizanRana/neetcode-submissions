class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = height[left], height[right]
        total_area = 0 

        while left <= right:
            num = 0
            if max_left <= max_right:
                num = height[left]
                max_left = max(max_left, height[left])
                left += 1
            else:
                num = height[right]
                max_right = max(max_right, height[right])
                right -= 1

            total_area += max(0, min(max_left, max_right) - num)
        
        return total_area

        