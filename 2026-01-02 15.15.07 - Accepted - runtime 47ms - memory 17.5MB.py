class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        # Sort by length
        words.sort(key=len)
        
        # dp[word] = longest chain ending at word
        dp = {}
        max_len = 1
        
        for word in words:
            dp[word] = 1
            
            # Try removing each character
            for i in range(len(word)):
                predecessor = word[:i] + word[i+1:]
                if predecessor in dp:
                    dp[word] = max(dp[word], dp[predecessor] + 1)
            
            max_len = max(max_len, dp[word])
        
        return max_len