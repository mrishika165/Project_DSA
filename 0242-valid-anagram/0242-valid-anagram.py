from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False 
        d = {}
        for ch in s:
            if ch in d:
                d[ch] +=1 
            else:
                d[ch] = 1 
        freq = {}
        for c in t:
            if c in freq:
                freq[c] += 1 
            else:
                freq[c] = 1 
        if d == freq:
            return True 
        else:
            return False


           