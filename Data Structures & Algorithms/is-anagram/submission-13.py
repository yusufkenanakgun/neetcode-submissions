class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1 = {}
        d2 = {}
        for i in range(len(s)):
            d1[s[i]] = d1.get(s[i],0) + 1
        for i in range(len(t)):
            d2[t[i]] = d2.get(t[i],0) + 1
        for x in d1:
            if d1[x] != d2.get(x,0):
                return False
        for x in d2:
            if d2[x] != d1.get(x,0):
                return False
        return True;
