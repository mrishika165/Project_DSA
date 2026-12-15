class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a','e','i','o','u'}
        v_c = 0 
        for ch in s[0:k]:
            if ch in vowels:
                v_c += 1 
        max_c = v_c 

        n = len(s)
        for i in range(n-k):
            if s[i] in vowels:
                v_c -= 1 
            if s[k+i] in vowels:
                v_c += 1 
            max_c = max(max_c,v_c)
        return max_c