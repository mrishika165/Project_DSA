class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        left = 0 
        max_fruits = 0 
        d = {}
        for right in range(len(fruits)):
            fruit = fruits[right]
            d[fruit] = d.get(fruit,0)+1 
            while len(d)>2:
                left_fruit = fruits[left]
                d[left_fruit] -= 1 
                if d[left_fruit]==0:
                    del d[left_fruit]
                left += 1 
            w_l = right -left + 1 
            if w_l>max_fruits:
                max_fruits = w_l 
        return max_fruits