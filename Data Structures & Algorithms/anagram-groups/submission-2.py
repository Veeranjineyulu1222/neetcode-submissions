from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store=defaultdict(list)
        
        for word in strs:
            key=''.join(sorted(word))

  
            store[key].append(word)
        return list(store.values())