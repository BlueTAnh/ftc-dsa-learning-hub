#Problem 1
# Time: O(n + m)
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        need = {}                       
        for ch in ransomNote:
            need[ch] = need.get(ch, 0) + 1

        have = {}                       
        for ch in magazine:
            have[ch] = have.get(ch, 0) + 1

        for ch in need:                 
            if need[ch] > have.get(ch, 0):
                return False           
        return True
#Problem 2
#Time: O(n)
class Solution:
    def firstUniqChar(self, s: str) -> int:

        count = {}
        s_list = list(s)

        for char in s_list:
            count[char] = count.get(char, 0) + 1

        for i in range(len(s_list)):
            if count[s_list[i]] == 1:
                return i

        return -1
#Problem 3
#Time: O(n)
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts = {}
        for num in arr:
            counts[num] = counts.get(num, 0) + 1
        
        return len(set(counts.values())) == len(counts.values())





             


             
