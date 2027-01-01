class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hashmap={}

        for i in range(len(nums)):
            if nums[i] not in hashmap:
                hashmap[nums[i]]=1
            else:
                hashmap[nums[i]]+=1
        
        buckets=[[] for _ in range(len(nums)+1)]

        for num,freq in hashmap.items():
            buckets[freq].append(num)
        result=[]

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                result.append(num)

                if len(result)==k:
                    return result


        