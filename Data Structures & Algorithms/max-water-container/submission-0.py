class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1

        maxArea = 0

        while i < j:
            newArea = min(heights[i], heights[j]) * (j-i)
            print(newArea)
            if newArea > maxArea:
                maxArea = newArea
            elif heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        
        return maxArea




        