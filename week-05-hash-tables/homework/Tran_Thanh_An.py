# ===== PROBLEM 1: Ransom Note (LC383) =====
# Time: O(n + m)
# Where n is len of magazine, m is len of ransomNote

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        magDict = {}

        for char in magazine:
            magDict[char] = magDict.get(char, 0) + 1

        for char in ransomNote:
            if magDict.get(char, 0) == 0:
                return False

            magDict[char] -= 1

        return True

# ===== PROBLEM 2: First Unique Character in a String (LC387) =====
# Time: O(n)

class Solution:
    def firstUniqChar(self, s: str) -> int:
        sDict = {}

        for char in s:
            sDict[char] = sDict.get(char, 0) + 1
        
        for i, char in enumerate(s):
            if sDict[char] == 1:
                return i
        
        return -1

# ===== PROBLEM 3: Unique Number of Occurrences (LC1207) =====
# Time: O(n)

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        arrDict = {}
        occSet = set()

        for num in arr:
            arrDict[num] = arrDict.get(num, 0) + 1

        for value in arrDict.values():
            if value in occSet:
                return False
            occSet.add(value)

        return True

# ===== PROBLEM 4: Group Anagrams (LC49) =====
# Time: O(nklogk)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        wordDict = {}

        for word in strs:
            sortedWord = ''.join(sorted(word))
            wordDict.setdefault(sortedWord, []).append(word)

        return list(wordDict.values())
