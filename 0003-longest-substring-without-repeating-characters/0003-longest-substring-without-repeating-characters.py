class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        answer = 0 
        # for i in range(len(s)):
        #     for j in range(i,len(s)):
        #         subString =s[i:j+1]
        #         if len(subString)== len(set(subString)):
        #             answer = max(answer,len(subString))
        # return answer

        count = 0 
        left = 0 
        seen = {}
        for right in range(len(s)):
            char = s[right]
            if char in seen and seen[char]>=left:
                left = seen[char]+1 
            
            seen[char] = right
            w_l = right-left + 1 
            if w_l>count:
                count = w_l 
        return count
            
