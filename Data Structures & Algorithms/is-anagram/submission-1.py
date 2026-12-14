class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def anagram(s):
            hms={}
            for char in s:
                if char not in hms:
                    hms[char]=1
                else:
                    hms[char]+=1
            return hms
        if anagram(s)==anagram(t):
            return True
        return False
            

        