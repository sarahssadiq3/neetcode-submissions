class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        list_nums = set(nums)
        max_count = 0
        
        count = 1

        if len(nums) == 0:
            return 0
        print(list_nums)

        for n in list_nums:
            if (n -1) not in list_nums:
                count = 1
                while (count + n) in list_nums:
                    count += 1
                max_count = max(count, max_count)
        return max_count


        