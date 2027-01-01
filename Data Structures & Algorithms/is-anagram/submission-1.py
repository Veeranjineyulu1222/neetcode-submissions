class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        hashmap={}

        for i in range(len(s)):
            if s[i] not in hashmap:
                hashmap[s[i]]=1
            else:
                hashmap[s[i]]+=1

        for i in range(len(t)):
            if t[i] in hashmap:
                hashmap[t[i]]-=1
            else:
                return False
        if all(freq==0 for freq in hashmap.values()):
            return True
        return False
