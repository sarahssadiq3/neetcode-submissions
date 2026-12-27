class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        word = list(s)
        max_length = 0
        L = 0
        seen = set()

        if len(s) == 1:
            return 1


        for R in range(0, len(s)):
            while s[R] in seen:
                seen.remove(s[L])
                L += 1
            seen.add(s[R])
            max_length = max(max_length, R - L + 1)

        return max_length
