class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_new = ''.join(ch.lower() for ch in s if ch.isalnum())
        return s_new == s_new[::-1]