class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        w_c = blocks[0:k].count('W')
        min_c = w_c
        n = len(blocks)
        for i in range(n-k):
            if blocks[i]=='W':
                w_c -= 1 
            if blocks[k+i]=='W':
                w_c += 1 
            min_c = min(min_c,w_c)
        return min_c