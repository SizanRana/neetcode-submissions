from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        chars_len = defaultdict(int)
        max_len = 0

        for i in range(len(s)):
            chars_len[s[i]] += 1

            if (i - l + 1) - max(chars_len.values()) > k:
                chars_len[s[l]] -= 1
                l += 1
            
            max_len = max(max_len, i - l + 1)


            

        return max_len

        