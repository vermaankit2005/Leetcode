class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        count, i, j = 0, 0, 0

        len_g = len(g)
        len_s = len(s)

        while i < len_g and j < len_s:
            if s[j] >= g[i]:
                count += 1
                j += 1
                i += 1
                continue
            
            j += 1
        
        return count