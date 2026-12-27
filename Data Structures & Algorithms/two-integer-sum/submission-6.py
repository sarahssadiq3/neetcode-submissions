class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen = {}


        if len(nums) == 2:
            return [0,1]
        
        for i,n in enumerate(nums):
            if target - n in seen:
                return [seen[target-n], i]
            seen[n] = i

        