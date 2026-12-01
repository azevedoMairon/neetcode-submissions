import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        pattern = r'[^A-Za-z0-9]'
        palindrome = re.sub(pattern, '', s).lower()
        left = 0
        right = len(palindrome) - 1

        while left < right:
            if palindrome[left] != palindrome[right]:
                return False
            
            left += 1
            right -= 1

        return True