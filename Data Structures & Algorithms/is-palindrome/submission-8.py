class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_str = re.sub(r"[^a-z0-9]", "", s.lower())
        L, R = 0, len(cleaned_str) - 1

        while L < R:
            if cleaned_str[L] == cleaned_str[R]:
                L += 1
                R -= 1
            else:
                return False
        return True
            