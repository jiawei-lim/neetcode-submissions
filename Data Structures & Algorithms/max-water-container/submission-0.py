class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0
        

        pointer_a = 0
        pointer_b = len(heights)-1
        
        while pointer_a != pointer_b:
            height_a = heights[pointer_a]
            height_b = heights[pointer_b]
            current_water = (pointer_b - pointer_a) * min(height_a,height_b)
            if current_water > max_water:
                max_water = current_water
            
            if height_a <= height_b:
                pointer_a += 1
            
            if height_b < height_a:
                pointer_b -= 1
        
        return max_water