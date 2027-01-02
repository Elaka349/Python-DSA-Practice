class solution:
    def twoSum(self,nums,target):
        seen={}
        for i in range(len(nums)):
            needed=target-nums[i]
            if needed in seen:
                return [seen[needed],i]
            seen[nums[i]]=i
        return []
obj=solution()
print(obj.twoSum([10,2,6,6],12))
    
                