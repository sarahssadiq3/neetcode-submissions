class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        max_count = 0
        L = 0

        if(len(s) == 1):
            return 1

        for R in range(len(s)):
            while s[R] in seen:
                seen.remove(s[L])
                L += 1
            seen.add(s[R])
            max_count = max(R-L + 1, max_count)
        
        return max_count
            
