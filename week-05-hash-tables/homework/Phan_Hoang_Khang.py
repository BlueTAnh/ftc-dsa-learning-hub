# Problem 1: Ransome Note
# Time: O(m + n)
# Where m is the length of ransomNote, n is the length of magazine
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}

        for char in magazine:
            count[char] = count.get(char, 0) + 1

        for c in ransomNote:
            if c not in count or count[c] <= 0:
                return False
            
            count[c] -=1

        return True

# Problem 2: First Unique Character in a String
# Time: O(n)
class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}

        s_list = list(s)

        for char in s:
            count[char] = count.get(char, 0) + 1

        for i in range(len(s_list)):
            if count[s_list[i]] == 1:
                return i

        return -1

# Problem 3: Unique Number of Occurrences
# Time: O(n)
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}

        for num in arr:
            count[num] = count.get(num, 0) + 1

        return len(set(count.values())) == len(count.values())