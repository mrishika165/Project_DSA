class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        count = 0 
        matching ={'(':')'}
        for char in s:
            if char in matching:
                stack.append(matching[char])
            else:
                if stack and stack[-1] == char:
                    stack.pop()
                else:
                    count += 1 
        return count + len(stack)
        
