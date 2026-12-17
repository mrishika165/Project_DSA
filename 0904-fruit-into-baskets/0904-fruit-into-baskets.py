class Solution:
    def totalFruit(self, f: List[int]) -> int:
        d = {}
        left,res= 0,0
        for right in range(len(f)):
            d[f[right]] = d.get(f[right],0) + 1 
            while len(d) >2:
                d[f[left]] -= 1 
                if d[f[left]]==0:
                    del d[f[left]]
                left += 1
            res = max(res,right-left+1)
        return res
