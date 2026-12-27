class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for n in nums:
            if n in counter:
                counter[n] += 1
            else:
                counter[n] = 1
        ans = []
        sorted_counter = dict(sorted(counter.items(), key=lambda pair: pair[1], reverse=True))
        return list(sorted_counter.keys())[:k]
        

            
