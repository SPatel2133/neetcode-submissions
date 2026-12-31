class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1 = sorted(list(s))
        list2 = sorted(list(t))
        return list1 == list2
        
        