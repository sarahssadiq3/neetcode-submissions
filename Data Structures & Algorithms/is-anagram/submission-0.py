class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if( len(s) != len(t)):
            return False
        
        distinctLettersS = set(s)
        for i in distinctLettersS:
            if(i not in t):
                return False
            if(s.count(i) != t.count(i)):
                return False

        return True
        