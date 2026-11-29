class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:

        wordset = set(wordDict)
        @cache
        def dp(i: int) -> bool:
            if i == len(s):
                return True
            
            for j in range(i, len(s)):
                substr = s[i: j+1]

                if substr not in wordset:
                    continue
                
                if dp(j+1):
                    return True

            return False
        
        return dp(0)