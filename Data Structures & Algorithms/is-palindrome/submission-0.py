class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = re.sub(r"[^a-zA-Z0-9\s]", "", s)
        
        new_string = "".join(clean_string.split(" ")).lower()

        return new_string == new_string[::-1]