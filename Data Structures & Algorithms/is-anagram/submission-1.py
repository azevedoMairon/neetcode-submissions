class Solution:
    def populateLetter(self, character: str, letters: dict()) -> None:
        if character not in letters:
                letters[character] = 0

        return None

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        letters = dict()
        for character in s:
            self.populateLetter(character, letters)
            letters[character] += 1
        
        for character in t:
            self.populateLetter(character, letters)
            letters[character] -= 1

        for value in letters:
            if letters[value] != 0:
                return False

        return True        