class solution:
    def commonelement(self,nums1,nums2):
        count={}
        for num in nums1:
            count[num]=count.get(num,0)+1
        result=[]
        for num in nums2:
            if count.get(num,0)>0:
                result.append(num)
                count[num]-=1
        return result
obj=solution()
print(obj.commonelement([1,2,2,3],[2,2,3,3]))
