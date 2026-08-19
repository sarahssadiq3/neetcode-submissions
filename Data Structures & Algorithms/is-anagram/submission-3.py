class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        
        hashMapS = {}
        hashMapT = {}
        count = 0

        while count < len(s):
            hashMapS[s[count]] = 1 + hashMapS.get(s[count], 0)
            hashMapT[t[count]] = 1 + hashMapT.get(t[count], 0)
            count += 1
        
        return hashMapS == hashMapT
        
        