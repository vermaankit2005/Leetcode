class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        if len(s) == 0:
            return 0
        
        # O(N log N)
        g.sort()
        s.sort()
        
        cookie_i, n_cookies = 0, len(s)
        child_i, n_children = 0, len(g)
        
        result = 0
        while child_i < n_children and cookie_i < n_cookies:
            
            if g[child_i] > s[cookie_i]:
                cookie_i += 1  # try next cookie
                continue
            
            result += 1
            cookie_i += 1
            child_i += 1

        return result