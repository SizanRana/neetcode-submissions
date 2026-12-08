class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        character_set = set()
        result = 0

        for r in range(len(s)):
            while s[r] in character_set:
                character_set.remove(s[l])
                l += 1
            character_set.add(s[r])
            result = max(result, r - l + 1)
        
        return result


