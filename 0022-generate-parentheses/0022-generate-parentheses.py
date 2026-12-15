class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []
        stack = [("",0,0)]
        while stack:
            current,open_c,close = stack.pop()
            if len(current) == 2*n:
                result.append(current)
                continue 
            if open_c<n:
                stack.append((current + "(",open_c+1,close))
            if close<open_c:
                stack.append((current+")",open_c,close+1))
        return result